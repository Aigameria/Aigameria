"""Modular, Resumable Ingestion & Normalization Pipeline (Ingest -> Raw Archive -> Normalized DB).

Stages:
1. RAW ARCHIVING: Every downloaded or dropped payload is persisted byte-for-byte to
   backend-aigameria/data/raw_archive/ and indexed in raw_ingest_archive with SHA-256.
2. NORMALIZATION & ISOLATION:
   - Resolves game aliases (e.g. 'gta' -> 'gta-v', 'fifa24' -> 'fifa').
   - Enforces strict football isolation (zero football terms in non-football games).
   - Classifies and routes records to:
     - button_actions: granular button mapping, trial behavior, timing.
     - combo_moves: skill sequences for gamepad trainer.
     - topics: coach topics, stage markers, stream URLs.
     - puzzle_nodes: step-by-step puzzle walkthroughs.
     - training_records: layered gameplay data (controls, tactics, maps, glitch, qa, links).
3. DEDUPLICATION: Computes SHA-1 dedupe keys per entity, idempotent upserts.
4. RESUMABILITY: Tracks archive processing state in ingest_state; safe to re-run anytime.
"""
import hashlib
import json
import logging
import os
import re
import time
from pathlib import Path
from typing import Any

from . import config, isolation, puzzles
from .db import get_db, init_db

log = logging.getLogger("aigameria.pipeline")

RAW_ARCHIVE_DIR = Path(config.DB_PATH).parent / "raw_archive"
RAW_ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)

FOOTBALL_MARKER_RX = re.compile(
    r"4-3-3|4-2-3-1|real madrid|mbapp|vinicius|bellingham|haland|haaland|finesse|"
    r"goalkeeper|fullback|winger|striker|penalt", re.I,
)

ALIAS_MAP = {
    "gta": "gta-v",
    "gta5": "gta-v",
    "gtav": "gta-v",
    "grand-theft-auto-v": "gta-v",
    "fifa24": "fifa",
    "fifa-24": "fifa",
    "fifa23": "fifa",
    "ea-sports-fc-27": "fc27",
    "ea-sports-fc-26": "fc27",
    "ea-fc": "fc27",
    "apex-legends": "apex",
    "cyberpunk-2077": "cyberpunk",
    "league-of-legends": "lol",
    "pubg-battlegrounds": "pubg",
    "red-dead-redemption-2": "red-dead",
    "rdr2": "red-dead",
    "genshin-impact": "genshin",
    "call-of-duty-modern-warfare-4-warzone-hq": "warzone",
    "warzone-hq": "warzone",
    "cod-warzone": "warzone",
    "re4": "resident-evil-4",
    "tlou2": "the-last-of-us-2",
    "gow": "god-of-war",
    "cs": "cs2",
    "csgo": "cs2",
    "ow2": "overwatch-2",
    "overwatch": "overwatch-2",
    "r6": "rainbow-six-siege",
    "siege": "rainbow-six-siege",
    "mc": "minecraft",
    "t8": "tekken-8",
    "tekken": "tekken-8",
    "sf6": "street-fighter-6",
    "street-fighter": "street-fighter-6",
}


def resolve_slug(game_id: str) -> str:
    gid = (game_id or "").lower().strip()
    return ALIAS_MAP.get(gid, gid)


def compute_sha256(data: bytes | str) -> str:
    raw = data.encode("utf-8") if isinstance(data, str) else data
    return hashlib.sha256(raw).hexdigest()


def compute_training_dedupe(game_id: str, layer: str, title: str, body: str) -> str:
    h = hashlib.sha1(f"{game_id}::{layer}::{title}::{body[:300]}".encode("utf-8", "replace")).hexdigest()
    return f"{game_id}::{layer}::{h[:16]}"


def compute_button_dedupe(game_id: str, platform: str, button_id: str) -> str:
    return f"{game_id}::{platform}::{button_id}"


def archive_raw_payload(source: str, source_type: str, payload: list[dict] | dict, game_id: str = "") -> str:
    """Store raw payload on disk and record in raw_ingest_archive table."""
    payload_str = json.dumps(payload, ensure_ascii=False)
    checksum = compute_sha256(payload_str)
    archive_id = f"arch::{checksum[:16]}"
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    # Write to raw disk archive
    date_prefix = time.strftime("%Y%m%d_%H%M%S", time.gmtime())
    safe_source = re.sub(r"[^a-zA-Z0-9_-]+", "_", source)[:30]
    archive_file = RAW_ARCHIVE_DIR / f"{date_prefix}_{safe_source}_{checksum[:8]}.json"
    archive_file.write_text(payload_str, encoding="utf-8")

    init_db()
    db = get_db()
    rec_count = len(payload) if isinstance(payload, list) else 1
    db.execute(
        """INSERT INTO raw_ingest_archive (
            archive_id, source, source_type, game_id, payload_json, checksum, record_count, created_at, status
        ) VALUES (?,?,?,?,?,?,?,?,?)
        ON CONFLICT(archive_id) DO UPDATE SET
            payload_json=excluded.payload_json, record_count=excluded.record_count""",
        (archive_id, source, source_type, game_id, payload_str, checksum, rec_count, now, "archived")
    )
    db.commit()
    return archive_id


def normalize_record(item: dict[str, Any], now: str) -> dict[str, str]:
    """Route a single item into its canonical normalized table."""
    db = get_db()
    raw_gid = str(item.get("game_id", "")).lower().strip()
    game_id = resolve_slug(raw_gid)
    if not game_id:
        return {"status": "skipped", "reason": "missing_game_id"}

    # Football isolation
    is_football = isolation.is_football_game(game_id)
    text_blob = f"{item.get('title','')} {item.get('body','')} {item.get('normal_action_en','')} {item.get('headline_en','')}"
    if not is_football and FOOTBALL_MARKER_RX.search(text_blob):
        return {"status": "skipped", "reason": "football_isolation_violation"}

    # 0. Game Definition
    if item.get("kind") == "game" or ("name_en" in item and "realm" in item and "rating_label_en" in item):
        platforms_val = json.dumps(item.get("platforms", ["pc"])) if isinstance(item.get("platforms"), list) else str(item.get("platforms", '["pc"]'))
        db.execute(
            """INSERT INTO games (
                game_id, name_en, name_fa, realm, genre, platforms, avatar_override,
                is_football, rating_label_en, rating_value, stat_one_label_en, stat_one_value,
                stat_two_label_en, stat_two_value, accent_color
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(game_id) DO UPDATE SET
                name_en=excluded.name_en, name_fa=excluded.name_fa, realm=excluded.realm,
                genre=excluded.genre, platforms=excluded.platforms, accent_color=excluded.accent_color""",
            (
                game_id,
                item.get("name_en", game_id.title()),
                item.get("name_fa", item.get("name_en", game_id.title())),
                item.get("realm", "shooter"),
                item.get("genre", "shooter"),
                platforms_val,
                item.get("avatar_override"),
                1 if is_football else 0,
                item.get("rating_label_en", "Competitive Rating"),
                int(item.get("rating_value", 92)),
                item.get("stat_one_label_en", "Precision Window"),
                int(item.get("stat_one_value", 88)),
                item.get("stat_two_label_en", "Tactical Depth"),
                int(item.get("stat_two_value", 94)),
                item.get("accent_color", "#38BDF8"),
            )
        )
        for alias in item.get("aliases", []):
            try:
                db.execute("INSERT OR REPLACE INTO game_aliases (alias, game_id) VALUES (?, ?)", (alias.lower().strip(), game_id))
            except Exception:
                pass
        return {"status": "inserted", "table": "games", "key": game_id}

    # 1. Button Action Mapping
    if "button_id" in item or "trial_behavior_en" in item or item.get("kind") == "button_action":
        btn_id = str(item.get("button_id", "")).lower().strip()
        platform = str(item.get("platform", "ps5")).lower().strip()
        key = compute_button_dedupe(game_id, platform, btn_id)
        db.execute(
            """INSERT INTO button_actions (
                dedupe_key, game_id, button_id, platform, label_en, label_fa,
                normal_action_en, normal_action_fa, trial_behavior_en, trial_behavior_fa,
                combo_context_en, combo_context_fa, timing_ms, updated_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                label_en=excluded.label_en, label_fa=excluded.label_fa,
                normal_action_en=excluded.normal_action_en, normal_action_fa=excluded.normal_action_fa,
                trial_behavior_en=excluded.trial_behavior_en, trial_behavior_fa=excluded.trial_behavior_fa,
                combo_context_en=excluded.combo_context_en, combo_context_fa=excluded.combo_context_fa,
                timing_ms=excluded.timing_ms, updated_at=excluded.updated_at""",
            (
                key, game_id, btn_id, platform,
                item.get("label_en", item.get("label", "")), item.get("label_fa", ""),
                item.get("normal_action_en", item.get("action", "")), item.get("normal_action_fa", ""),
                item.get("trial_behavior_en", item.get("trial", "")), item.get("trial_behavior_fa", ""),
                item.get("combo_context_en", item.get("combo_context", "")), item.get("combo_context_fa", ""),
                int(item.get("timing_ms", 0)), now
            )
        )
        return {"status": "inserted", "table": "button_actions", "key": key}

    # 2. Coach Topic
    if "topic_id" in item and "tips_en" in item:
        top_id = str(item["topic_id"]).lower().strip()
        key = f"{game_id}::{top_id}"
        db.execute(
            """INSERT INTO topics (
                dedupe_key, game_id, topic_id, label_en, label_fa, headline_en, headline_fa,
                tips_en, tips_fa, video_url, poster_url, stage_mode, stage_title,
                stage_subtitle, stage_markers, updated_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                label_en=excluded.label_en, label_fa=excluded.label_fa,
                headline_en=excluded.headline_en, headline_fa=excluded.headline_fa,
                tips_en=excluded.tips_en, tips_fa=excluded.tips_fa,
                video_url=excluded.video_url, poster_url=excluded.poster_url,
                stage_mode=excluded.stage_mode, stage_title=excluded.stage_title,
                stage_subtitle=excluded.stage_subtitle, stage_markers=excluded.stage_markers,
                updated_at=excluded.updated_at""",
            (
                key, game_id, top_id,
                item.get("label_en", ""), item.get("label_fa", ""),
                item.get("headline_en", ""), item.get("headline_fa", ""),
                json.dumps(item.get("tips_en", []), ensure_ascii=False),
                json.dumps(item.get("tips_fa", []), ensure_ascii=False),
                item.get("video_url", ""), item.get("poster_url", ""),
                item.get("stage_mode", "map"), item.get("stage_title", ""),
                item.get("stage_subtitle", ""),
                json.dumps(item.get("stage_markers", []), ensure_ascii=False), now
            )
        )
        return {"status": "inserted", "table": "topics", "key": key}

    # 3. Combo Move
    if "skill_id" in item and "steps_en" in item and item.get("layer") != "puzzle":
        skill_id = str(item["skill_id"]).lower().strip()
        key = f"{game_id}::{skill_id}"
        db.execute(
            """INSERT INTO combo_moves (
                dedupe_key, game_id, skill_id, steps_en, steps_fa, timing_ms, updated_at
            ) VALUES (?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                steps_en=excluded.steps_en, steps_fa=excluded.steps_fa,
                timing_ms=excluded.timing_ms, updated_at=excluded.updated_at""",
            (
                key, game_id, skill_id,
                json.dumps(item.get("steps_en", []), ensure_ascii=False),
                json.dumps(item.get("steps_fa", []), ensure_ascii=False),
                int(item.get("timing_ms", 200)), now
            )
        )
        return {"status": "inserted", "table": "combo_moves", "key": key}

    # 4. Puzzle Node
    if item.get("layer") == "puzzle" and item.get("steps_en"):
        puzzles.upsert_nodes([item])
        # Also mirror into training_records for layer="puzzle"
        key = compute_training_dedupe(game_id, "puzzle", item.get("title", ""), str(item.get("body", "")))
        gmeta = db.execute("SELECT genre, platforms FROM games WHERE game_id = ?", (game_id,)).fetchone()
        db.execute(
            """INSERT INTO training_records (
                dedupe_key, game_id, genre, platforms, layer, title, body, source, url, updated_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                title=excluded.title, body=excluded.body, updated_at=excluded.updated_at""",
            (
                key, game_id,
                gmeta["genre"] if gmeta else "story",
                gmeta["platforms"] if gmeta else '["pc","ps5"]',
                "puzzle", item.get("title", ""), str(item.get("body", "")),
                item.get("source", "puzzle_pack"), item.get("url", ""), now
            )
        )
        return {"status": "inserted", "table": "puzzle_nodes", "key": key}

    # 5. Standard Training Record (controls, tactics, maps, glitch, qa, links, etc.)
    layer = item.get("layer") or "qa"
    title = str(item.get("title", "")).strip()
    body = str(item.get("body", "")).strip()
    if not title or not body:
        return {"status": "skipped", "reason": "empty_title_or_body"}

    key = compute_training_dedupe(game_id, layer, title, body)
    gmeta = db.execute("SELECT genre, platforms FROM games WHERE game_id = ?", (game_id,)).fetchone()
    genre = item.get("genre") or (gmeta["genre"] if gmeta else "unknown")
    platforms = json.dumps(item.get("platforms")) if item.get("platforms") else (gmeta["platforms"] if gmeta else '["pc"]')

    db.execute(
        """INSERT INTO training_records (
            dedupe_key, game_id, genre, platforms, layer, title, body, source, url, updated_at
        ) VALUES (?,?,?,?,?,?,?,?,?,?)
        ON CONFLICT(dedupe_key) DO UPDATE SET
            title=excluded.title, body=excluded.body, source=excluded.source,
            url=excluded.url, updated_at=excluded.updated_at""",
        (key, game_id, genre, platforms, layer, title, body, item.get("source", "pack"), item.get("url", ""), now)
    )
    return {"status": "inserted", "table": "training_records", "key": key}


def process_archive(archive_id: str) -> dict[str, Any]:
    """Normalize and ingest all records from an archived payload."""
    db = get_db()
    row = db.execute("SELECT * FROM raw_ingest_archive WHERE archive_id = ?", (archive_id,)).fetchone()
    if not row:
        return {"status": "not_found", "archive_id": archive_id}

    payload = json.loads(row["payload_json"])
    items = payload if isinstance(payload, list) else [payload]
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    counts = {"inserted": 0, "skipped": 0, "by_table": {}}
    for item in items:
        res = normalize_record(item, now)
        if res.get("status") == "inserted":
            counts["inserted"] += 1
            tbl = res.get("table", "unknown")
            counts["by_table"][tbl] = counts["by_table"].get(tbl, 0) + 1
        else:
            counts["skipped"] += 1

    db.execute(
        "UPDATE raw_ingest_archive SET status = 'normalized', processed_at = ?, record_count = ? WHERE archive_id = ?",
        (now, counts["inserted"], archive_id)
    )
    db.commit()
    return {"status": "ok", "archive_id": archive_id, "results": counts}


def ingest_and_normalize_pack(file_path: str, source_label: str = "") -> dict[str, Any]:
    """End-to-end ingestion: archives raw payload and normalizes into DB."""
    p = Path(file_path)
    if not p.exists():
        return {"status": "file_not_found", "path": str(p)}
    raw_text = p.read_text(encoding="utf-8")
    payload = json.loads(raw_text)
    label = source_label or p.name
    archive_id = archive_raw_payload(source=label, source_type="pack", payload=payload)
    report = process_archive(archive_id)
    return {"status": "ok", "file": p.name, "archive_id": archive_id, "report": report}
