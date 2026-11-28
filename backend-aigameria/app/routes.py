"""Routes — FastAPI REST API, gameId-isolated, EN/FA language safe."""
from datetime import datetime, timezone
import hashlib
import json
from typing import Any

import httpx
from fastapi import APIRouter, File, HTTPException, Query, UploadFile

from . import avatars, cache, config, gamepad_sequences, isolation, menu_api, puzzles, screen_analyze, search_engine, training_ingest
from .db import get_db

router = APIRouter(prefix="/api/v1")

FALLBACK_STREAM = "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4"
# Verified 200/video-mp4 from the live server (googleapis is geo-403 there).
_SERVER_VERIFIED_STREAMS = [
    "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4",
    "https://media.w3.org/2010/05/sintel/trailer.mp4",
]


def _lang(value: str) -> str:
    lang = (value or "en").lower()[:2]
    if lang not in ("en", "fa"):
        raise HTTPException(status_code=422, detail="lang must be 'en' or 'fa'")
    return lang


GAME_ALIASES: dict[str, str] = {
    "gta": "gta-v",
    "gta5": "gta-v",
    "gtav": "gta-v",
    "grand-theft-auto": "gta-v",
    "grand-theft-auto-v": "gta-v",
    "fifa": "fifa",
    "fifa24": "fifa",
    "fifa-24": "fifa",
    "fifa23": "fifa",
    "ea-sports-fifa": "fifa",
    "fc": "fc27",
    "fc27": "fc27",
    "ea-fc": "fc27",
    "ea-sports-fc": "fc27",
    "ea-sports-fc-27": "fc27",
    "ea-sports-fc-26": "fc27",
    "apex-legends": "apex",
    "cyberpunk-2077": "cyberpunk",
    "league-of-legends": "lol",
    "league": "lol",
    "pubg-battlegrounds": "pubg",
    "red-dead-redemption-2": "red-dead",
    "rdr2": "red-dead",
    "genshin-impact": "genshin",
    "warzone-hq": "warzone",
    "cod-warzone": "warzone",
    "call-of-duty-warzone": "warzone",
    "call-of-duty": "cod",
    "modern-warfare": "cod",
    "re4": "resident-evil-4",
    "tlou2": "the-last-of-us-2",
    "gow": "god-of-war",
    "cs": "cs2",
    "csgo": "cs2",
    "counter-strike": "cs2",
    "rl": "rocket-league",
    "sc2": "starcraft",
    "nba": "nba2k",
    "nba-2k": "nba2k",
    "ow2": "overwatch-2",
    "overwatch": "overwatch-2",
    "r6": "rainbow-six-siege",
    "siege": "rainbow-six-siege",
    "rainbow6": "rainbow-six-siege",
    "r6s": "rainbow-six-siege",
    "mc": "minecraft",
    "t8": "tekken-8",
    "tekken": "tekken-8",
    "sf6": "street-fighter-6",
    "street-fighter": "street-fighter-6",
}


def resolve_game_id(raw_id: str) -> str:
    gid = (raw_id or "").lower().strip()
    if not gid:
        return ""
    # 1. Exact match in games
    row = get_db().execute("SELECT game_id FROM games WHERE game_id = ?", (gid,)).fetchone()
    if row:
        return row["game_id"]
    # 2. Check alias table if exists
    try:
        alias_row = get_db().execute("SELECT game_id FROM game_aliases WHERE alias = ?", (gid,)).fetchone()
        if alias_row:
            return alias_row["game_id"]
    except Exception:
        pass
    # 3. Static alias mapping
    if gid in GAME_ALIASES:
        return GAME_ALIASES[gid]
    # 4. Canonical name match
    name_row = get_db().execute(
        "SELECT game_id FROM games WHERE LOWER(name_en) = ? OR LOWER(name_fa) = ?",
        (gid, gid)
    ).fetchone()
    if name_row:
        return name_row["game_id"]
    return gid


def record_search_gap(query: str, category: str = "all", game_id_requested: str = "", hit_count: int = 0) -> None:
    """Telemetry: logs empty or low-hit queries so missing games/data surface as priority expansion targets."""
    q_clean = (query or "").strip().lower()
    if not q_clean:
        return
    gap_id = hashlib.sha1(f"{category}:{game_id_requested}:{q_clean}".encode("utf-8")).hexdigest()
    now_iso = datetime.now(timezone.utc).isoformat()
    try:
        db = get_db()
        db.execute(
            """
            INSERT INTO search_gaps (gap_id, query, category, game_id_requested, hit_count, lookup_count, last_searched_at)
            VALUES (?, ?, ?, ?, ?, 1, ?)
            ON CONFLICT(gap_id) DO UPDATE SET
              hit_count = excluded.hit_count,
              lookup_count = search_gaps.lookup_count + 1,
              last_searched_at = excluded.last_searched_at
            """,
            (gap_id, q_clean, category, game_id_requested, hit_count, now_iso),
        )
        db.commit()
    except Exception:
        pass


def _game_row(game_id: str) -> Any:
    canonical_id = resolve_game_id(game_id)
    row = get_db().execute("SELECT * FROM games WHERE game_id = ?", (canonical_id,)).fetchone()
    if not row:
        record_search_gap(game_id, category="game", game_id_requested=game_id, hit_count=0)
        # Unknown game → isolated 404, never another game's data.
        raise HTTPException(status_code=404, detail=f"unknown game '{game_id}'")
    return row


def _topic_rows(game_id: str) -> list[dict[str, Any]]:
    canonical_id = resolve_game_id(game_id)
    rows = get_db().execute(
        "SELECT * FROM topics WHERE game_id = ? ORDER BY topic_id", (canonical_id,)
    ).fetchall()
    items = [dict(r) for r in rows]
    # Final isolation gate — defensive (data is already WHERE-scoped).
    return isolation.assert_isolated(canonical_id, items)


def _localize(item: dict[str, Any], lang: str, fields: list[tuple[str, str]]) -> dict[str, Any]:
    out: dict[str, Any] = {"game_id": item["game_id"], "topic_id": item["topic_id"]}
    for en_field, fa_field in fields:
        val = item[en_field] if lang == "en" else item[fa_field]
        if lang == "en" and isinstance(val, str):
            val = isolation.sanitize_en_text(val)
        out[en_field.replace("_en", "").replace("_fa", "")] = val
    return out


@router.get("/menu")
def menu(lang: str = Query(default="en")) -> dict[str, Any]:
    """API-driven menu: every tile, label, brand name and version the frontend
    shows comes from here — zero hardcoded UI data in the frontend."""
    lang = _lang(lang)
    return {"success": True, "data": menu_api.get_menu(lang)}


@router.get("/health")
def health() -> dict[str, Any]:
    return {"success": True, "service": "aigameria-api", "stream_cache_ttl": config.STREAM_CACHE_TTL_SECONDS}


@router.get("/games")
def list_games(
    lang: str = Query(default="en"),
    genre: str = Query(default=""),
    platform: str = Query(default=""),
    q: str = Query(default=""),
) -> dict[str, Any]:
    """Catalog with genre/platform filters and search — scales to 500+ games (indexed)."""
    lang = _lang(lang)
    q_norm = q.lower().strip()
    rows = get_db().execute("SELECT * FROM games ORDER BY game_id").fetchall()
    items = []
    for row in rows:
        d = dict(row)
        platforms = json.loads(d.get("platforms") or '["pc"]')
        if genre and d.get("genre", "unknown") != genre.lower():
            continue
        if platform and platform.lower() not in platforms:
            continue
        name = d["name_en"] if lang == "en" else d["name_fa"]
        if q_norm:
            matched_alias = False
            for alias, target in GAME_ALIASES.items():
                if q_norm in alias and target == d["game_id"]:
                    matched_alias = True
                    break
            if not (
                q_norm in d["game_id"].lower()
                or q_norm in d["name_en"].lower()
                or q_norm in d["name_fa"].lower()
                or q_norm in d.get("genre", "").lower()
                or q_norm in d.get("realm", "").lower()
                or matched_alias
            ):
                continue
        items.append({
            "game_id": d["game_id"],
            "name": name,
            "realm": d["realm"],
            "genre": d.get("genre", "unknown"),
            "platforms": json.loads(d.get("platforms") or '["pc"]') if isinstance(d.get("platforms"), str) else (d.get("platforms") or ["pc"]),
            "rating_label": d["rating_label_en"] if lang == "en" else isolation.sanitize_en_text(d["rating_label_en"]),
            "rating_value": d["rating_value"],
            "accent_color": d["accent_color"],
        })
    return {"success": True, "data": {"games": items, "count": len(items)}}


@router.get("/games/{game_id}")
def get_game(game_id: str, lang: str = Query(default="en")) -> dict[str, Any]:
    lang = _lang(lang)
    d = dict(_game_row(game_id))
    topics = _topic_rows(d["game_id"])
    topic_items = []
    for t in topics:
        topic_items.append({
            **_localize(t, lang, [("headline_en", "headline_fa"), ("label_en", "label_fa")]),
            "video_url": t["video_url"],
            "poster_url": t["poster_url"],
            "stage": {
                "mode": t["stage_mode"],
                "title": t["stage_title"] if lang == "en" else isolation.sanitize_en_text(t["stage_title"]),
                "subtitle": t["stage_subtitle"] if lang == "en" else isolation.sanitize_en_text(t["stage_subtitle"]),
                "markers": json.loads(t["stage_markers"]),
            },
        })
    return {"success": True, "data": {"game": {**d}, "topics": topic_items}}


@router.get("/coach/{game_id}/topics/{topic_id}")
def coach_topic(game_id: str, topic_id: str, lang: str = Query(default="en")) -> dict[str, Any]:
    """Topic-locked coaching: tips strictly for (gameId, topicId) — nothing else."""
    lang = _lang(lang)
    game = dict(_game_row(game_id))
    row = get_db().execute(
        "SELECT * FROM topics WHERE game_id = ? AND topic_id = ?",
        (game["game_id"], topic_id),
    ).fetchone()
    if not row:
        # Missing data → isolated empty response for THIS game (never others').
        return {"success": True, "data": {"game_id": game["game_id"], "topic": None, "tips": []}}
    item = dict(row)
    tips = json.loads(item["tips_en"] if lang == "en" else item["tips_fa"])
    if lang == "en":
        tips = [isolation.sanitize_en_text(t) for t in tips]
    return {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "topic": _localize(item, lang, [("headline_en", "headline_fa"), ("label_en", "label_fa")]),
            "tips": tips,
            "video_url": item["video_url"],
            "poster_url": item["poster_url"],
        },
    }


@router.get("/media/stream/{game_id}")
def media_stream(game_id: str, topic_id: str = Query(default="")) -> dict[str, Any]:
    """Resolve a free direct stream link for (gameId, topic) with the 8-hour
    cache (TTL = 28800s). Metadata only — never downloads/stores video files."""
    game = dict(_game_row(game_id))
    cache_key = f"stream::{game['game_id']}::{topic_id.lower()}"

    def producer() -> tuple[str, str]:
        row = None
        if topic_id:
            row = get_db().execute(
                "SELECT video_url FROM topics WHERE game_id = ? AND topic_id = ?",
                (game["game_id"], topic_id),
            ).fetchone()
        candidate = row["video_url"] if row else FALLBACK_STREAM
        # HEAD probe: 200 + video/* → direct; anything else → verified fallback.
        try:
            with httpx.Client(timeout=8, follow_redirects=True) as client:
                resp = client.head(candidate)
                ctype = resp.headers.get("content-type", "")
                if resp.status_code in (200, 206) and (ctype.startswith("video/") or ctype == ""):
                    return candidate, "direct"
                # Some CDNs reject HEAD but serve ranged GETs — try once.
                if resp.status_code in (403, 405):
                    get_resp = client.get(candidate, headers={"Range": "bytes=0-1024"})
                    ctype = get_resp.headers.get("content-type", "")
                    if get_resp.status_code in (200, 206) and ctype.startswith("video/"):
                        return candidate, "direct"
        except Exception:
            pass
        # Last resort: first server-verified direct stream.
        for url in _SERVER_VERIFIED_STREAMS:
            try:
                with httpx.Client(timeout=8, follow_redirects=True) as client:
                    resp = client.head(url)
                    if resp.status_code in (200, 206):
                        return url, "fallback"
            except Exception:
                continue
        return FALLBACK_STREAM, "fallback"

    try:
        entry = cache.get_or_refresh(cache_key, game["game_id"], producer)
    except cache.ControlledCacheError as err:
        raise HTTPException(status_code=503, detail=f"stream source unavailable: {err}") from err
    return {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "topic_id": topic_id,
            "url": entry["url"],
            "source": entry["source"],
            "from_cache": bool(entry.get("from_cache")),
            "stale": bool(entry.get("stale", False)),
            "expires_at": entry["expires_at"],
            "ttl_seconds": config.STREAM_CACHE_TTL_SECONDS,
        },
    }


@router.get("/stage/{game_id}")
def stage(game_id: str, topic_id: str = Query(default="")) -> dict[str, Any]:
    """Stage/projector data for Ai-petros-game-analyz (strictly per gameId)."""
    game = dict(_game_row(game_id))
    if topic_id:
        row = get_db().execute(
            "SELECT * FROM topics WHERE game_id = ? AND topic_id = ?",
            (game["game_id"], topic_id),
        ).fetchone()
    else:
        row = get_db().execute(
            "SELECT * FROM topics WHERE game_id = ? ORDER BY topic_id LIMIT 1",
            (game["game_id"],),
        ).fetchone()
    if not row:
        return {"success": True, "data": {"game_id": game["game_id"], "stage": None}}
    item = dict(row)
    # Football pitch only for football games (defense-in-depth vs data errors).
    if item["stage_mode"] == "pitch" and not game["is_football"]:
        item["stage_mode"] = "map"
    return {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "stage": {
                "mode": item["stage_mode"],
                "title": item["stage_title"],
                "subtitle": item["stage_subtitle"],
                "markers": json.loads(item["stage_markers"]),
            },
            "topic_id": item["topic_id"],
        },
    }


@router.post("/media/analyze")
@router.post("/stage/analyze")
async def media_analyze(
    file: UploadFile = File(default=None),
    hint: str = Query(default=""),
    lang: str = Query(default="en"),
) -> dict[str, Any]:
    """Screen-aware analysis of a phone photo/video-frame of a TV/monitor:
    glare-resilient screen ROI + OCR → gameId/chapter/puzzle identification →
    exact step-by-step solution + platform buttons + style .glb + 8h stream.
    Upload bytes stay in memory; NO temp files and NO video files persist."""
    lang = _lang(lang)
    raw = await file.read() if file is not None else b""
    if raw and len(raw) > screen_analyze.MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="upload too large")
    vision = screen_analyze.analyze_photo(raw, {"text": hint, "platform": ""})
    text = f"{vision['hud_text']} {hint}"
    game_id, game_conf = puzzles.detect_game(text)
    if not game_id:
        return {"success": True, "data": {
            "game_id": "", "confidence": 0.0, "puzzle": {"resolved": False},
            "screen_roi": vision["screen_roi"], "hud_text": vision["hud_text"],
            "platform": vision["platform"], "prompt_buttons": vision["prompt_buttons"],
            "message": "no game recognized — send more of the screen or a hint",
        }}
    game = dict(_game_row(game_id))  # isolated 404 for unknown games
    puzzle = puzzles.resolve_puzzle(game["game_id"], text)
    av = avatars.resolve_avatar(dict(game), animation_state="speaking")
    cache_key = f"stream::{game['game_id']}::puzzle-walkthrough"

    def producer():
        return screen_walkthrough_stream(game["game_id"])

    try:
        entry = cache.get_or_refresh(cache_key, game["game_id"], producer)
    except cache.ControlledCacheError as err:
        raise HTTPException(status_code=502, detail=f"stream resolve failed: {err}")
    url, source = entry["url"], entry["source"]
    resp = {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "genre": game.get("genre", "story"),
            "platform": vision["platform"] or "ps5",
            "confidence": round(min(1.0, game_conf * 0.6 + (puzzle.get("confidence", 0.5) * 0.4)), 2),
            "puzzle": puzzle,
            "hud_text": vision["hud_text"],
            "screen_roi": vision["screen_roi"],
            "prompt_buttons": vision["prompt_buttons"],
            "avatar": av,
            "walkthrough_stream": {"url": url, "source": source, "ttl_seconds": config.STREAM_CACHE_TTL_SECONDS,
                                   "from_cache": entry["from_cache"]},
            "temp_files_deleted": True,
            "video_files_on_disk": 0,
        },
    }
    items = isolation.assert_isolated(game["game_id"], [resp["data"]])
    if not items:  # defensive — must never happen for same-game data
        return {"success": True, "data": {"game_id": "", "puzzle": {"resolved": False}}}
    return resp


def screen_walkthrough_stream(game_id: str) -> tuple[str, str]:
    """Producer for the 8h-cached walkthrough stream of the analyzed game."""
    row = get_db().execute(
        "SELECT video_url FROM topics WHERE game_id = ? ORDER BY topic_id LIMIT 1", (game_id,)
    ).fetchone()
    candidate = row["video_url"] if row else FALLBACK_STREAM
    try:
        with httpx.Client(timeout=8, follow_redirects=True) as client:
            resp = client.head(candidate)
            ctype = resp.headers.get("content-type", "")
            if resp.status_code in (200, 206) and (ctype.startswith("video/") or ctype == ""):
                return candidate, "direct"
            if resp.status_code in (403, 405):
                get_resp = client.get(candidate, headers={"Range": "bytes=0-1024"})
                if get_resp.status_code in (200, 206) and get_resp.headers.get("content-type", "").startswith("video/"):
                    return candidate, "direct"
    except Exception:
        pass
    return _SERVER_VERIFIED_STREAMS[0], "fallback"


@router.get("/training/{game_id}")
def training(game_id: str, layer: str = Query(default=""), q: str = Query(default=""), lang: str = Query(default="en")) -> dict[str, Any]:
    """Structured training records (controls/tactics/maps/glitch/qa/links) for
    ONE game — strict gameId isolation + EN purity; layer/keyword filters."""
    lang = _lang(lang)
    game = dict(_game_row(game_id))
    sql = "SELECT game_id, layer, title, body, source, url FROM training_records WHERE game_id = ?"
    params: list[Any] = [game["game_id"]]
    if layer:
        sql += " AND layer = ?"
        params.append(layer.lower())
    if q:
        sql += " AND (title LIKE ? OR body LIKE ?)"
        like = f"%{q}%"
        params.extend([like, like])
    sql += " ORDER BY layer, updated_at DESC LIMIT 200"
    rows = [dict(r) for r in get_db().execute(sql, params).fetchall()]
    items = isolation.assert_isolated(game["game_id"], rows)
    if lang == "en":
        items = [it for it in items if not any("؀" <= ch <= "ۿ" for ch in f"{it['title']} {it['body']}")]
        for it in items:
            it["title"] = isolation.sanitize_en_text(it["title"])
            it["body"] = isolation.sanitize_en_text(it["body"])
    counts = {}
    for it in items:
        counts[it["layer"]] = counts.get(it["layer"], 0) + 1
    return {"success": True, "data": {"game_id": game["game_id"], "records": items, "counts_by_layer": counts}}


@router.get("/gamepad/{game_id}")
def gamepad(
    game_id: str,
    platform: str = Query(default=""),
    lang: str = Query(default="en")
) -> dict[str, Any]:
    """Button mappings, trial actions and combos data for Controller Trainer (strictly per gameId)."""
    lang = _lang(lang)
    game = dict(_game_row(game_id))
    
    # Combos
    rows = get_db().execute(
        "SELECT * FROM combo_moves WHERE game_id = ? ORDER BY skill_id", (game["game_id"],)
    ).fetchall()
    items = [dict(r) for r in rows]
    items = isolation.assert_isolated(game["game_id"], items)
    out = []
    for it in items:
        steps = json.loads(it["steps_en"] if lang == "en" else it["steps_fa"])
        if lang == "en":
            steps = [isolation.sanitize_en_text(s) for s in steps]
        out.append({"skill_id": it["skill_id"], "steps": steps, "timing_ms": it["timing_ms"]})

    # Granular button mappings & trial/trainer actions
    button_sql = (
        "SELECT game_id, button_id, platform, label_en, label_fa, normal_action_en, normal_action_fa, "
        "trial_behavior_en, trial_behavior_fa, combo_context_en, combo_context_fa, timing_ms "
        "FROM button_actions WHERE game_id = ?"
    )
    b_params: list[Any] = [game["game_id"]]
    if platform:
        button_sql += " AND platform = ?"
        b_params.append(platform.lower().strip())
    button_sql += " ORDER BY platform, button_id"
    b_rows = [dict(r) for r in get_db().execute(button_sql, b_params).fetchall()]
    b_items = isolation.assert_isolated(game["game_id"], b_rows)
    buttons = []
    for b in b_items:
        buttons.append({
            "button_id": b["button_id"],
            "platform": b["platform"],
            "label": b["label_en"] if lang == "en" else (b["label_fa"] or b["label_en"]),
            "normal_action": b["normal_action_en"] if lang == "en" else (b["normal_action_fa"] or b["normal_action_en"]),
            "trial_behavior": b["trial_behavior_en"] if lang == "en" else (b["trial_behavior_fa"] or b["trial_behavior_en"]),
            "combo_context": b["combo_context_en"] if lang == "en" else (b["combo_context_fa"] or b["combo_context_en"]),
            "timing_ms": b["timing_ms"],
        })

    if len(buttons) == 0:
        record_search_gap(f"gamepad:{game['game_id']}", category="button", game_id_requested=game["game_id"], hit_count=0)

    return {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "combos": out,
            "buttons": buttons,
            "button_count": len(buttons),
            "sequences": gamepad_sequences.sequences_for(game["game_id"], lang),
        },
    }


@router.get("/gamepad/{game_id}/buttons")
def gamepad_buttons(
    game_id: str,
    platform: str = Query(default=""),
    lang: str = Query(default="en")
) -> dict[str, Any]:
    """Granular button-to-action trial mapping for one game and platform."""
    data = gamepad(game_id=game_id, platform=platform, lang=lang)["data"]
    return {
        "success": True,
        "data": {
            "game_id": data["game_id"],
            "platform": platform or "all",
            "buttons": data["buttons"],
            "count": data["button_count"],
        }
    }


@router.get("/search/suggest")
def search_suggest(
    q: str = Query(default=""),
    game_id: str = Query(default=""),
    preferred_games: str = Query(default=""),
    platform: str = Query(default=""),
    realm: str = Query(default=""),
    lang: str = Query(default="en"),
    limit: int = Query(default=8),
) -> dict[str, Any]:
    """Instant progressive autocomplete & narrowing with synonym intent normalization,
    behavior-aware personalized ranking, and zero dead-end guarantee."""
    lang = _lang(lang)
    data = search_engine.suggest_search_candidates(
        q=q,
        game_id=game_id,
        preferred_games_raw=preferred_games,
        platform=platform,
        realm=realm,
        lang=lang,
        limit=min(limit, 25),
    )
    return {"success": True, "data": data}


@router.get("/search")
def search(
    q: str = Query(default=""),
    game_id: str = Query(default=""),
    preferred_games: str = Query(default=""),
    platform: str = Query(default=""),
    layer: str = Query(default=""),
    realm: str = Query(default=""),
    lang: str = Query(default="en"),
    limit: int = Query(default=30),
) -> dict[str, Any]:
    """Universal search across games, training records (tricks, maps, controls, qa),
    topics, and gamepad button trial actions — behavior-ranked with zero dead-ends."""
    lang = _lang(lang)
    q_clean = (q or "").strip()
    preferred_list = [g.strip().lower() for g in preferred_games.split(",") if g.strip()]

    if not q_clean:
        return {
            "success": True,
            "data": {
                "query": "", "counts": {"games": 0, "records": 0, "topics": 0, "buttons": 0, "total": 0},
                "games": [], "records": [], "topics": [], "buttons": [], "match_type": "none"
            }
        }

    canonical_game_id = resolve_game_id(game_id) if game_id else ""
    norm_query, query_tokens = search_engine.normalize_query_text(q_clean)
    like = f"%{q_clean}%"
    norm_like = f"%{norm_query}%"

    # 1. Matching Games
    games_sql = "SELECT * FROM games WHERE 1=1"
    games_params: list[Any] = []
    if canonical_game_id:
        games_sql += " AND game_id = ?"
        games_params.append(canonical_game_id)
    if realm:
        games_sql += " AND realm = ?"
        games_params.append(realm.lower().strip())
    games_rows = [dict(r) for r in get_db().execute(games_sql, games_params).fetchall()]
    matched_games = []
    for g in games_rows:
        matched_alias = False
        for alias, target in GAME_ALIASES.items():
            if (q_clean.lower() in alias or norm_query in alias) and target == g["game_id"]:
                matched_alias = True
                break
        for alias, target in search_engine.GAME_ALIAS_MAP.items():
            if (q_clean.lower() in alias or norm_query in alias) and target == g["game_id"]:
                matched_alias = True
                break
        if (
            q_clean.lower() in g["game_id"].lower()
            or q_clean.lower() in g["name_en"].lower()
            or q_clean.lower() in g["name_fa"].lower()
            or norm_query in g["name_en"].lower()
            or q_clean.lower() in g.get("genre", "").lower()
            or q_clean.lower() in g.get("realm", "").lower()
            or matched_alias
        ):
            matched_games.append({
                "game_id": g["game_id"],
                "name": g["name_en"] if lang == "en" else g["name_fa"],
                "realm": g["realm"],
                "genre": g.get("genre", "unknown"),
                "platforms": json.loads(g.get("platforms") or '["pc"]') if isinstance(g.get("platforms"), str) else (g.get("platforms") or ["pc"]),
            })

    # 2. Matching Training Records (Tricks, maps, controls, qa, links, etc.)
    rec_sql = (
        "SELECT game_id, layer, title, body, source, url FROM training_records "
        "WHERE (title LIKE ? OR body LIKE ? OR title LIKE ? OR body LIKE ?)"
    )
    rec_params: list[Any] = [like, like, norm_like, norm_like]
    if canonical_game_id:
        rec_sql += " AND game_id = ?"
        rec_params.append(canonical_game_id)
    if layer:
        rec_sql += " AND layer = ?"
        rec_params.append(layer.lower().strip())
    rec_sql += " ORDER BY updated_at DESC LIMIT ?"
    rec_params.append(limit)
    raw_rec = [dict(r) for r in get_db().execute(rec_sql, rec_params).fetchall()]
    matched_records = []
    for it in raw_rec:
        isolated = isolation.assert_isolated(it["game_id"], [it])
        if isolated:
            rec = isolated[0]
            if lang == "en":
                rec["title"] = isolation.sanitize_en_text(rec["title"])
                rec["body"] = isolation.sanitize_en_text(rec["body"])
            matched_records.append(rec)

    # 3. Matching Topics
    top_sql = (
        "SELECT game_id, topic_id, label_en, label_fa, headline_en, headline_fa, stage_mode, stage_title "
        "FROM topics WHERE (headline_en LIKE ? OR headline_fa LIKE ? OR label_en LIKE ? OR label_fa LIKE ? OR tips_en LIKE ?)"
    )
    top_params: list[Any] = [like, like, like, like, like]
    if canonical_game_id:
        top_sql += " AND game_id = ?"
        top_params.append(canonical_game_id)
    top_sql += " LIMIT ?"
    top_params.append(limit)
    raw_topics = [dict(r) for r in get_db().execute(top_sql, top_params).fetchall()]
    matched_topics = []
    for t in raw_topics:
        isolated = isolation.assert_isolated(t["game_id"], [t])
        if isolated:
            item = isolated[0]
            matched_topics.append({
                "game_id": item["game_id"],
                "topic_id": item["topic_id"],
                "label": item["label_en"] if lang == "en" else (item["label_fa"] or item["label_en"]),
                "headline": item["headline_en"] if lang == "en" else (item["headline_fa"] or item["headline_en"]),
                "stage_mode": item["stage_mode"],
                "stage_title": item["stage_title"],
            })

    # 4. Matching Button Actions
    btn_sql = (
        "SELECT game_id, button_id, platform, label_en, label_fa, normal_action_en, normal_action_fa, "
        "trial_behavior_en, trial_behavior_fa, combo_context_en, combo_context_fa, timing_ms "
        "FROM button_actions WHERE (label_en LIKE ? OR normal_action_en LIKE ? OR trial_behavior_en LIKE ? OR combo_context_en LIKE ?)"
    )
    btn_params: list[Any] = [like, like, like, like]
    if canonical_game_id:
        btn_sql += " AND game_id = ?"
        btn_params.append(canonical_game_id)
    if platform:
        btn_sql += " AND platform = ?"
        btn_params.append(platform.lower().strip())
    btn_sql += " LIMIT ?"
    btn_params.append(limit)
    raw_btns = [dict(r) for r in get_db().execute(btn_sql, btn_params).fetchall()]
    matched_buttons = []
    for b in raw_btns:
        isolated = isolation.assert_isolated(b["game_id"], [b])
        if isolated:
            item = isolated[0]
            matched_buttons.append({
                "game_id": item["game_id"],
                "button_id": item["button_id"],
                "platform": item["platform"],
                "label": item["label_en"] if lang == "en" else (item["label_fa"] or item["label_en"]),
                "normal_action": item["normal_action_en"] if lang == "en" else (item["normal_action_fa"] or item["normal_action_en"]),
                "trial_behavior": item["trial_behavior_en"] if lang == "en" else (item["trial_behavior_fa"] or item["trial_behavior_en"]),
                "combo_context": item["combo_context_en"] if lang == "en" else (item["combo_context_fa"] or item["combo_context_en"]),
                "timing_ms": item["timing_ms"],
            })

    # Affinity sorting if preferred_games provided
    if preferred_list:
        def _affinity_rank(item_gid: str) -> int:
            gid = str(item_gid).lower().strip()
            if gid in preferred_list:
                return preferred_list.index(gid)
            return 999

        matched_games.sort(key=lambda g: _affinity_rank(g["game_id"]))
        matched_records.sort(key=lambda r: _affinity_rank(r["game_id"]))
        matched_buttons.sort(key=lambda b: _affinity_rank(b["game_id"]))

    total_hits = len(matched_games) + len(matched_records) + len(matched_topics) + len(matched_buttons)
    match_type = "direct"

    # ZERO DEAD-END FALLBACK (Tier 4 Closest Match)
    if total_hits == 0:
        match_type = "closest"
        # Gather closest suggestions from search_engine
        suggest_data = search_engine.suggest_search_candidates(
            q=q_clean,
            game_id=canonical_game_id,
            preferred_games_raw=preferred_games,
            platform=platform,
            realm=realm,
            lang=lang,
            limit=limit,
        )
        for s in suggest_data.get("suggestions", []):
            stype = s.get("type")
            if stype == "game":
                matched_games.append({
                    "game_id": s["game_id"],
                    "name": s["game_name"],
                    "realm": realm or "general",
                    "genre": "closest_match",
                    "platforms": [platform or "pc"],
                    "match_type": "closest",
                })
            elif stype in ("tactics", "maps", "qa", "controls"):
                matched_records.append({
                    "game_id": s["game_id"],
                    "layer": stype,
                    "title": s["title"],
                    "body": s.get("subtitle", ""),
                    "source": "closest_match",
                    "url": s.get("action_url", ""),
                    "match_type": "closest",
                })
            elif stype == "button":
                matched_buttons.append({
                    "game_id": s["game_id"],
                    "button_id": s["id"].split("::")[-1],
                    "platform": platform or "ps5",
                    "label": s["title"],
                    "normal_action": s.get("subtitle", ""),
                    "trial_behavior": "Adaptive trainer fallback",
                    "combo_context": "",
                    "timing_ms": 120,
                    "match_type": "closest",
                })
        total_hits = len(matched_games) + len(matched_records) + len(matched_topics) + len(matched_buttons)

    if total_hits < 3 and match_type != "closest":
        record_search_gap(q_clean, category="search", game_id_requested=canonical_game_id, hit_count=total_hits)

    return {
        "success": True,
        "data": {
            "query": q_clean,
            "match_type": match_type,
            "counts": {
                "games": len(matched_games),
                "records": len(matched_records),
                "topics": len(matched_topics),
                "buttons": len(matched_buttons),
                "total": total_hits,
            },
            "games": matched_games,
            "records": matched_records,
            "topics": matched_topics,
            "buttons": matched_buttons,
        }
    }


@router.get("/search/gaps")
def search_gaps(
    category: str = Query(default=""),
    unresolved_only: bool = Query(default=False),
    limit: int = Query(default=50),
) -> dict[str, Any]:
    """Surfaces search and lookup gaps where queries yielded zero or low results."""
    sql = "SELECT gap_id, query, category, game_id_requested, hit_count, lookup_count, last_searched_at FROM search_gaps WHERE 1=1"
    params: list[Any] = []
    if category:
        sql += " AND category = ?"
        params.append(category.lower().strip())
    if unresolved_only:
        sql += " AND hit_count = 0"
    sql += " ORDER BY lookup_count DESC, last_searched_at DESC LIMIT ?"
    params.append(min(max(limit, 1), 200))

    try:
        rows = [dict(r) for r in get_db().execute(sql, params).fetchall()]
        total_count = get_db().execute("SELECT count(*) FROM search_gaps").fetchone()[0]
        unresolved_count = get_db().execute("SELECT count(*) FROM search_gaps WHERE hit_count = 0").fetchone()[0]
    except Exception:
        rows = []
        total_count = 0
        unresolved_count = 0

    return {
        "success": True,
        "data": {
            "gaps": rows,
            "total_distinct_gaps": total_count,
            "unresolved_gaps": unresolved_count,
            "count": len(rows),
        }
    }


@router.get("/ava/{game_id}")
def ava(
    game_id: str,
    topic_id: str = Query(default=""),
    lang: str = Query(default="en"),
    voice: str = Query(default="false"),
    animation: str = Query(default="idle"),
) -> dict[str, Any]:
    """AVA hologram coach: text/state + style-matched .glb avatar during
    voice/speech playback (style follows the game's genre; per-game override
    wins; fallback is always a valid model — never a broken path)."""
    lang = _lang(lang)
    game = dict(_game_row(game_id))
    voice_active = voice.lower() in ("1", "true", "yes")
    animation_state = "speaking" if voice_active else (
        animation if animation in ("listening", "idle") else "idle"
    )
    row = get_db().execute(
        "SELECT * FROM topics WHERE game_id = ? AND topic_id = ?",
        (game["game_id"], topic_id),
    ).fetchone() if topic_id else None
    headline = row["headline_en"] if (row and lang == "en") else (
        row["headline_fa"] if row else ("Coaching session ready" if lang == "en" else "جلسه مربیگری آماده است")
    )
    if lang == "en":
        headline = isolation.sanitize_en_text(str(headline))
    avatar = avatars.resolve_avatar(game, animation_state)
    return {
        "success": True,
        "data": {
            "game_id": game["game_id"],
            "lang": lang,
            "voice_active": voice_active,
            "state": "coaching",
            "text": headline,
            "style_key": avatar["style_key"],
            "glb_url": avatar["glb_url"],
            "animation_state": avatar["animation_state"],
        },
    }
