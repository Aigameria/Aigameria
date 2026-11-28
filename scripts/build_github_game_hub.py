#!/usr/bin/env python3
"""
High-speed parallel generator for AIGAMERIA GitHub Game Data Hub ("Docs-as-Code").
Generates per-game folders in `game-database/<game_id>/`:
  - data.json       (canonical machine-readable payload)
  - buttons.md      (Markdown table of PS5/Xbox/PC/Mobile buttons & trial behaviors)
  - tricks.md       (Markdown table of tactics, combos, mechanics & glitches)
  - maps.md         (Markdown table of maps, callouts & locations)
  - qa.md           (Markdown table of Q&A & troubleshooting)
  - README.md       (Game hub index)
  - game-database/README.md (Master database table index)
"""
import argparse
import concurrent.futures
import json
import os
import re
import sqlite3
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
DB_DIR = ROOT / "game-database"
ENV_FILE = ROOT / ".env"
BACKEND_DIR = ROOT / "backend-aigameria"
SQLITE_DB = BACKEND_DIR / ".data" / "aigameria_api.sqlite"

sys.path.insert(0, str(BACKEND_DIR))
try:
    from app import isolation
except ImportError:
    isolation = None

DEFAULT_GAMES = [
    {"id": "fc27", "name": "EA Sports FC 27", "realm": "sports", "genre": "sports"},
    {"id": "fifa", "name": "FIFA", "realm": "sports", "genre": "sports"},
    {"id": "gta-v", "name": "Grand Theft Auto V", "realm": "story", "genre": "sandbox"},
    {"id": "cs2", "name": "Counter-Strike 2", "realm": "shooter", "genre": "shooter"},
    {"id": "valorant", "name": "Valorant", "realm": "shooter", "genre": "shooter"},
    {"id": "warzone", "name": "Call of Duty: Warzone", "realm": "shooter", "genre": "battle_royale"},
    {"id": "cod", "name": "Call of Duty", "realm": "shooter", "genre": "shooter"},
    {"id": "elden-ring", "name": "Elden Ring", "realm": "story", "genre": "rpg"},
    {"id": "red-dead", "name": "Red Dead Redemption 2", "realm": "story", "genre": "story"},
    {"id": "cyberpunk", "name": "Cyberpunk 2077", "realm": "story", "genre": "rpg"},
    {"id": "dota2", "name": "Dota 2", "realm": "strategy", "genre": "moba"},
    {"id": "lol", "name": "League of Legends", "realm": "strategy", "genre": "moba"},
    {"id": "fortnite", "name": "Fortnite", "realm": "shooter", "genre": "battle_royale"},
    {"id": "apex", "name": "Apex Legends", "realm": "shooter", "genre": "battle_royale"},
    {"id": "pubg", "name": "PUBG: Battlegrounds", "realm": "shooter", "genre": "battle_royale"},
    {"id": "rocket-league", "name": "Rocket League", "realm": "sports_court", "genre": "racing"},
    {"id": "nba2k", "name": "NBA 2K", "realm": "sports_court", "genre": "sports_court"},
    {"id": "minecraft", "name": "Minecraft", "realm": "story", "genre": "sandbox"},
    {"id": "tekken-8", "name": "Tekken 8", "realm": "sports_court", "genre": "fighting"},
    {"id": "street-fighter-6", "name": "Street Fighter 6", "realm": "sports_court", "genre": "fighting"},
    {"id": "overwatch-2", "name": "Overwatch 2", "realm": "shooter", "genre": "hero_shooter"},
    {"id": "rainbow-six-siege", "name": "Rainbow Six Siege", "realm": "shooter", "genre": "tactical_shooter"},
    {"id": "god-of-war", "name": "God of War", "realm": "story", "genre": "story"},
    {"id": "resident-evil-4", "name": "Resident Evil 4", "realm": "story", "genre": "story"},
    {"id": "the-last-of-us-2", "name": "The Last of Us Part II", "realm": "story", "genre": "story"},
    {"id": "uncharted-4", "name": "Uncharted 4", "realm": "story", "genre": "story"},
    {"id": "assassins-creed", "name": "Assassin's Creed", "realm": "story", "genre": "story"},
    {"id": "genshin", "name": "Genshin Impact", "realm": "story", "genre": "rpg"},
    {"id": "starcraft", "name": "StarCraft II", "realm": "strategy", "genre": "strategy"},
    {"id": "efootball", "name": "eFootball", "realm": "sports", "genre": "sports"},
    {"id": "cod-mobile", "name": "Call of Duty: Mobile", "realm": "shooter", "genre": "mobile_competitive"},
    {"id": "wz-mobile", "name": "Warzone Mobile", "realm": "shooter", "genre": "battle_royale"},
    {"id": "pubg-mobile", "name": "PUBG Mobile", "realm": "shooter", "genre": "battle_royale"},
    {"id": "free-fire", "name": "Free Fire", "realm": "shooter", "genre": "battle_royale"},
    {"id": "mlbb", "name": "Mobile Legends: Bang Bang", "realm": "strategy", "genre": "moba"},
]

FOOTBALL_MARKER_RX = re.compile(
    r"\b(4-3-3|4-2-3-1|real madrid|mbapp[eé]|vinicius|bellingham|haaland|haland|"
    r"finesse|goalkeeper|fullback|winger|striker|penalty box|sbc|fut |ultimateteam)\b",
    re.I,
)


def load_env() -> None:
    if not ENV_FILE.exists():
        return
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def is_football_game(game_id: str) -> bool:
    if isolation:
        return isolation.is_football_game(game_id)
    return game_id.lower().strip() in {"fc27", "fc26", "fc25", "fifa", "efootball"}


def sanitize_payload_isolation(data: Dict[str, Any]) -> Dict[str, Any]:
    """Defense-in-depth: removes any football term leakages from non-football games."""
    gid = data.get("game_id", "")
    if is_football_game(gid):
        return data

    clean_buttons = []
    for b in data.get("buttons", []):
        blob = f"{b.get('label_en','')} {b.get('normal_action_en','')} {b.get('trial_behavior_en','')} {b.get('combo_context_en','')}"
        if not FOOTBALL_MARKER_RX.search(blob):
            clean_buttons.append(b)
    data["buttons"] = clean_buttons

    for layer_key in ("tricks", "maps", "qa"):
        clean_items = []
        for it in data.get(layer_key, []):
            blob = f"{it.get('title','')} {it.get('body','')}"
            if not FOOTBALL_MARKER_RX.search(blob):
                clean_items.append(it)
        data[layer_key] = clean_items
    return data


def call_gemini_json(prompt: str, api_key: str, model: str = "gemini-2.5-flash") -> Dict[str, Any]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.3,
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    text = raw["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(text)


def build_prompt(game: Dict[str, str]) -> str:
    football_clause = ""
    if not is_football_game(game["id"]):
        football_clause = "STRICT: Do NOT include football/soccer terms (e.g., striker, goalkeeper, penalty box, 4-3-3, finesse shot, Real Madrid, Mbappe) - this is NOT a football game."
    else:
        football_clause = "Include accurate football tactical and control depth for this sports title."

    return f"""Generate a comprehensive, accurate, English-first canonical gaming dataset for:
Game: {game['name']} (game_id: "{game['id']}", realm: "{game['realm']}", genre: "{game['genre']}").

STRICT RULES:
- Return ONLY valid JSON matching the exact schema below.
- {football_clause}
- Include at least:
  - 14 `buttons` covering PS5, Xbox, and PC (keyboard/mouse) with exact `normal_action_en`, `trial_behavior_en`, `combo_context_en`, and `timing_ms`.
  - 10 `tricks` (tactics, advanced mechanics, combos, glitches).
  - 8 `maps` (maps, arenas, key locations, callouts).
  - 10 `qa` (common player questions and actionable answers).

JSON SCHEMA:
{{
  "game_id": "{game['id']}",
  "game_name": "{game['name']}",
  "realm": "{game['realm']}",
  "genre": "{game['genre']}",
  "buttons": [
    {{
      "button_id": "cross",
      "platform": "ps5",
      "label_en": "Cross (X)",
      "normal_action_en": "Standard in-game action description...",
      "trial_behavior_en": "Controller Trainer reaction and timing verification...",
      "combo_context_en": "Advanced move or skill chaining context...",
      "timing_ms": 120
    }}
  ],
  "tricks": [
    {{"title": "...", "layer": "tactics", "body": "..."}}
  ],
  "maps": [
    {{"title": "...", "layer": "maps", "body": "..."}}
  ],
  "qa": [
    {{"title": "...", "layer": "qa", "body": "..."}}
  ]
}}"""


def md_escape(val: Any) -> str:
    return re.sub(r"\s+", " ", str(val or "")).replace("|", "\\|").strip()


def write_markdown_tables(game_dir: Path, data: Dict[str, Any]) -> None:
    game_name = data["game_name"]
    game_id = data["game_id"]

    # 1. buttons.md
    btn_lines = [
        f"# {game_name} — Button & Trial Action Matrix",
        "",
        f"Granular controller and keyboard/mouse mappings for **{game_name}** (`{game_id}`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.",
        "",
        "| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :---: |",
    ]
    for b in data.get("buttons", []):
        btn_lines.append(
            f"| {md_escape(b.get('platform'))} | `{md_escape(b.get('button_id'))}` | "
            f"{md_escape(b.get('label_en'))} | {md_escape(b.get('normal_action_en'))} | "
            f"{md_escape(b.get('trial_behavior_en'))} | {md_escape(b.get('combo_context_en'))} | "
            f"{md_escape(b.get('timing_ms', 0))} |"
        )
    (game_dir / "buttons.md").write_text("\n".join(btn_lines) + "\n", encoding="utf-8")

    # 2. tricks.md
    trick_lines = [
        f"# {game_name} — Tricks, Tactics & Mechanics",
        "",
        f"Master tactics, mechanical exploits, and execution combos for **{game_name}** (`{game_id}`).",
        "",
        "| Title | Layer | Details |",
        "| :--- | :--- | :--- |",
    ]
    for t in data.get("tricks", []):
        trick_lines.append(
            f"| **{md_escape(t.get('title'))}** | `{md_escape(t.get('layer', 'tactics'))}` | {md_escape(t.get('body'))} |"
        )
    (game_dir / "tricks.md").write_text("\n".join(trick_lines) + "\n", encoding="utf-8")

    # 3. maps.md
    map_lines = [
        f"# {game_name} — Maps, Locations & Callouts",
        "",
        f"Key competitive maps, callouts, and strategic territory guides for **{game_name}** (`{game_id}`).",
        "",
        "| Location / Map | Details |",
        "| :--- | :--- |",
    ]
    for m in data.get("maps", []):
        map_lines.append(f"| **{md_escape(m.get('title'))}** | {md_escape(m.get('body'))} |")
    (game_dir / "maps.md").write_text("\n".join(map_lines) + "\n", encoding="utf-8")

    # 4. qa.md
    qa_lines = [
        f"# {game_name} — Q&A & Troubleshooting",
        "",
        f"Common competitive questions, gameplay dilemmas, and verified answers for **{game_name}** (`{game_id}`).",
        "",
        "| Question | Answer |",
        "| :--- | :--- |",
    ]
    for q in data.get("qa", []):
        qa_lines.append(f"| **{md_escape(q.get('title'))}** | {md_escape(q.get('body'))} |")
    (game_dir / "qa.md").write_text("\n".join(qa_lines) + "\n", encoding="utf-8")

    # 5. README.md
    readme = [
        f"# {game_name} (`{game_id}`)",
        "",
        f"- **Realm:** `{data.get('realm')}` | **Genre:** `{data.get('genre')}`",
        f"- [Buttons & Trial Matrix](./buttons.md) ({len(data.get('buttons', []))} mapped inputs)",
        f"- [Tricks & Tactics](./tricks.md) ({len(data.get('tricks', []))} tactical mechanics)",
        f"- [Maps & Callouts](./maps.md) ({len(data.get('maps', []))} locations)",
        f"- [Q&A & Troubleshooting](./qa.md) ({len(data.get('qa', []))} verified solutions)",
        "- [Raw Canonical JSON](./data.json)",
        "",
        "> Canonical AIGAMERIA Docs-as-Code database entry.",
    ]
    (game_dir / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")


def seed_from_local_database(game: Dict[str, str]) -> Dict[str, Any]:
    """Seeds rich canonical dataset from existing SQLite database or generated packs."""
    data: Dict[str, Any] = {
        "game_id": game["id"],
        "game_name": game["name"],
        "realm": game["realm"],
        "genre": game["genre"],
        "buttons": [],
        "tricks": [],
        "maps": [],
        "qa": [],
    }

    if not SQLITE_DB.exists():
        return data

    try:
        con = sqlite3.connect(SQLITE_DB)
        con.row_factory = sqlite3.Row

        # Buttons
        b_rows = con.execute(
            """SELECT button_id, platform, label_en, normal_action_en, trial_behavior_en,
                      combo_context_en, timing_ms
               FROM button_actions WHERE game_id = ? ORDER BY platform, button_id""",
            (game["id"],),
        ).fetchall()
        for r in b_rows:
            data["buttons"].append({
                "button_id": r["button_id"],
                "platform": r["platform"],
                "label_en": r["label_en"],
                "normal_action_en": r["normal_action_en"],
                "trial_behavior_en": r["trial_behavior_en"],
                "combo_context_en": r["combo_context_en"],
                "timing_ms": r["timing_ms"],
            })

        # Training records by layer
        t_rows = con.execute(
            "SELECT layer, title, body FROM training_records WHERE game_id = ? ORDER BY updated_at DESC",
            (game["id"],),
        ).fetchall()
        for r in t_rows:
            layer = r["layer"]
            item = {"title": r["title"], "layer": layer, "body": r["body"]}
            if layer in ("maps", "map"):
                data["maps"].append(item)
            elif layer in ("qa", "faq"):
                data["qa"].append(item)
            else:
                data["tricks"].append(item)
        con.close()
    except Exception as e:
        print(f"Warning: could not seed {game['id']} from local db: {e}", file=sys.stderr)

    return sanitize_payload_isolation(data)


def process_game(game: Dict[str, str], api_key: str, model: str, force: bool, from_db_only: bool) -> str:
    game_dir = DB_DIR / game["id"]
    json_path = game_dir / "data.json"
    if json_path.exists() and not force:
        return f"SKIP {game['id']} (already exists)"

    game_dir.mkdir(parents=True, exist_ok=True)

    if from_db_only or not api_key:
        data = seed_from_local_database(game)
    else:
        try:
            prompt = build_prompt(game)
            data = call_gemini_json(prompt, api_key=api_key, model=model)
            data = sanitize_payload_isolation(data)
        except Exception as err:
            print(f"Gemini API fallback for {game['id']}: {err} -> using canonical local DB", file=sys.stderr)
            data = seed_from_local_database(game)

    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_markdown_tables(game_dir, data)
    return (
        f"OK   {game['id']:<18} (buttons={len(data.get('buttons', [])):2d}, "
        f"tricks={len(data.get('tricks', [])):2d}, maps={len(data.get('maps', [])):2d}, "
        f"qa={len(data.get('qa', [])):2d})"
    )


def write_master_index() -> None:
    lines = [
        "# AIGAMERIA Canonical Game Database",
        "",
        "Welcome to the **AIGAMERIA GitHub Game Data Hub ('Docs-as-Code')**. Clean, verified Markdown tables and machine-readable JSON packs for every supported title in the AIGAMERIA ecosystem.",
        "",
        "| Game ID | Game Name | Realm | Buttons | Tricks | Maps | Q&A | Hub |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    for json_path in sorted(DB_DIR.glob("*/data.json")):
        try:
            d = json.loads(json_path.read_text(encoding="utf-8"))
            gid = d.get("game_id", json_path.parent.name)
            name = d.get("game_name", gid)
            lines.append(
                f"| `{gid}` | **{md_escape(name)}** | `{md_escape(d.get('realm', 'unknown'))}` | "
                f"{len(d.get('buttons', []))} | {len(d.get('tricks', []))} | "
                f"{len(d.get('maps', []))} | {len(d.get('qa', []))} | [Open](./{gid}/README.md) |"
            )
        except Exception:
            continue

    lines.extend([
        "",
        "---",
        "### Ingestion & Sync",
        "To bulk-ingest this entire directory into the live SQLite database (`aigameria_api.sqlite`), run:",
        "```bash",
        "python3 scripts/ingest_github_game_hub.py",
        "```",
    ])
    (DB_DIR / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    load_env()
    parser = argparse.ArgumentParser(description="AIGAMERIA GitHub Game Hub Generator")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--model", default="gemini-2.5-flash")
    parser.add_argument("--games", nargs="*", help="Optional subset of game_ids (e.g. fc27 gta-v cs2)")
    parser.add_argument("--force", action="store_true", help="Force regenerate existing entries")
    parser.add_argument("--from-db", action="store_true", help="Seed directly from local SQLite database")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    use_from_db = args.from_db or not bool(api_key)

    if not api_key and not args.from_db:
        print("NOTE: GEMINI_API_KEY not found in environment or .env. Using canonical local database as data source.", file=sys.stderr)

    DB_DIR.mkdir(parents=True, exist_ok=True)
    targets = DEFAULT_GAMES
    if args.games:
        wanted = set(args.games)
        targets = [g for g in DEFAULT_GAMES if g["id"] in wanted]

    print(f"Generating AIGAMERIA Game Data Hub for {len(targets)} games (workers={args.workers}, from_db={use_from_db})...")
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(process_game, g, api_key, args.model, args.force, use_from_db) for g in targets]
        for fut in concurrent.futures.as_completed(futs):
            print(fut.result())

    write_master_index()
    print(f"Master index generated in {time.time() - t0:.2f}s -> {DB_DIR / 'README.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
