"""AIGAMERIA Universal Search & Instant Suggestion Engine.

Features:
1. Progressive Autocomplete & Narrowing (GET /api/v1/search/suggest).
2. Cross-locale query normalization & synonym intent mapping.
3. Behavior-aware affinity boost (recent/preferred games, platform).
4. Zero Dead-End Guarantee: 4-tier fallback chain (Exact -> Prefix -> Fuzzy -> Behavioral Closest).
5. Strict per-game football isolation (isolation.py honored).
"""
import difflib
import json
import re
from typing import Any, Dict, List, Optional, Set, Tuple

from . import isolation
from .db import get_db

PERSIAN_DIGIT_MAP = {
    '۰': '0', '۱': '1', '۲': '2', '۳': '3', '۴': '4',
    '۵': '5', '۶': '6', '۷': '7', '۸': '8', '۹': '9',
    '٠': '0', '١': '1', '٢': '2', '٣': '3', '٤': '4',
    '٥': '5', '٦': '6', '٧': '7', '٨': '8', '٩': '9',
}

# Cross-locale synonym / intent mapping to canonical English gaming terms
SYNONYM_INTENT_MAP: Dict[str, str] = {
    # Formations & Tactics
    "ترکیب": "formation",
    "ارنج": "lineup",
    "چیدمان": "formation",
    "تاکتیک": "tactics",
    "استراتژی": "tactics",
    "تکتیک": "tactics",
    "formation": "formation",
    "lineup": "lineup",
    "tactics": "tactics",
    "custom tactics": "tactics",
    # Actions & Mechanics
    "شوت": "shot",
    "پاس": "pass",
    "دفاع": "defense",
    "حمله": "attack",
    "دریبل": "dribble",
    "تکل": "tackle",
    "سانتر": "cross",
    "شیرجه": "dive",
    "سر": "header",
    "فینیس": "finesse",
    "کاور": "cover",
    "فلنک": "flank",
    "ایم": "aim",
    "اسموک": "smoke",
    "پیک": "peek",
    "کلاچ": "clutch",
    "فلش": "flash",
    "شلیک": "fire",
    "تیراندازی": "shoot",
    "ریکویل": "recoil",
    "هدشات": "headshot",
    "اسپری": "spray",
    # Controls & Controller Trainer
    "دکمه": "button",
    "دکمه‌ها": "buttons",
    "دسته": "gamepad",
    "کنترلر": "controller",
    "کامبو": "combo",
    "کمبو": "combo",
    "حرکت": "combo",
    "ترفند": "trick",
    "گلیچ": "glitch",
    "باگ": "glitch",
    "تنظیمات": "settings",
    "سنس": "sensitivity",
    "سنسیویتی": "sensitivity",
    "کلید": "button",
    # Maps & Locations
    "نقشه": "map",
    "مپ": "map",
    "مکان": "location",
    "اسپان": "spawn",
    "راش": "rush",
    # Shorthands
    "btn": "button",
    "sens": "sensitivity",
    "strat": "tactics",
    "guide": "tactics",
    "walkthrough": "walkthrough",
}

GAME_ALIAS_MAP: Dict[str, str] = {
    "gta": "gta-v",
    "gta5": "gta-v",
    "gtav": "gta-v",
    "gta 5": "gta-v",
    "gta vi": "gta-vi",
    "gta 6": "gta-vi",
    "gta6": "gta-vi",
    "fifa": "fifa",
    "fifa24": "fifa",
    "fifa-24": "fifa",
    "fifa23": "fifa",
    "fc": "fc27",
    "fc27": "fc27",
    "fc 27": "fc27",
    "fc25": "ea-fc-25",
    "fc 25": "ea-fc-25",
    "fc26": "ea-fc-26",
    "fc 26": "ea-fc-26",
    "ea-fc": "fc27",
    "ea fc": "fc27",
    "apex": "apex",
    "apex legends": "apex",
    "cyberpunk": "cyberpunk",
    "cp2077": "cyberpunk",
    "cs": "cs2",
    "csgo": "cs2",
    "counter strike": "cs2",
    "val": "valorant",
    "cod": "cod",
    "warzone": "warzone",
    "wz": "warzone",
    "rdr2": "red-dead",
    "rdr": "red-dead",
    "red dead": "red-dead",
    "elden": "elden-ring",
    "gow": "god-of-war",
    "t8": "tekken-8",
    "tekken": "tekken-8",
    "sf6": "street-fighter-6",
    "street fighter": "street-fighter-6",
    "rl": "rocket-league",
    "rocket league": "rocket-league",
    "mc": "minecraft",
    "nba": "nba2k",
    "wukong": "black-myth-wukong",
    "bg3": "baldur-s-gate-3",
    "witcher": "the-witcher-3",
    "poe2": "path-of-exile-2",
    "tarkov": "escape-from-tarkov",
    "dbd": "dead-by-daylight",
}


def normalize_query_text(value: str) -> Tuple[str, List[str]]:
    """Clean multi-locale text, replace Persian/Arabic digits, expand synonym intents."""
    cleaned = value or ""
    for k, v in PERSIAN_DIGIT_MAP.items():
        cleaned = cleaned.replace(k, v)

    cleaned = (
        cleaned.replace('ي', 'ی')
        .replace('ك', 'ک')
        .replace('\u200c', ' ')
        .replace('-', ' ')
        .replace('_', ' ')
    )
    # Remove excessive punctuation
    cleaned = re.sub(r"[^\w\s]", " ", cleaned)
    tokens = [t.lower().strip() for t in cleaned.split() if t.strip()]

    # Synonym intent expansion
    expanded_tokens: List[str] = []
    for token in tokens:
        expanded_tokens.append(token)
        if token in SYNONYM_INTENT_MAP:
            syn = SYNONYM_INTENT_MAP[token]
            if syn not in expanded_tokens:
                expanded_tokens.append(syn)

    normalized_str = " ".join(expanded_tokens)
    return normalized_str, expanded_tokens


def score_candidate(
    candidate_title: str,
    candidate_body: str,
    candidate_game_id: str,
    query_raw: str,
    query_tokens: List[str],
    preferred_games: List[str],
    platform: str,
    candidate_platform: str = "",
) -> Tuple[float, str]:
    """Scores candidate using 5 tiers + behavioral affinity boost."""
    title_norm = candidate_title.lower()
    body_norm = candidate_body.lower()
    q_norm = query_raw.lower().strip()
    gid_norm = candidate_game_id.lower().strip()

    score = 0.0
    match_type = "closest"

    # 1. Exact Match
    if q_norm and (q_norm == title_norm or q_norm == gid_norm):
        score = 100.0
        match_type = "exact"
    # 2. Prefix Match
    elif q_norm and (title_norm.startswith(q_norm) or gid_norm.startswith(q_norm)):
        score = 80.0
        match_type = "prefix"
    # 3. Multi-Token Match
    elif query_tokens and all(tok in title_norm or tok in body_norm for tok in query_tokens):
        score = 65.0
        match_type = "multi_token"
    # 4. Partial / Fuzzy Token Match
    elif query_tokens:
        matched_tokens = sum(1 for tok in query_tokens if tok in title_norm or tok in body_norm)
        if matched_tokens > 0:
            score = 35.0 + (30.0 * (matched_tokens / len(query_tokens)))
            match_type = "fuzzy"
        else:
            # Substring / ratio check
            ratio = difflib.SequenceMatcher(None, q_norm, title_norm[:len(q_norm) + 10]).ratio()
            if ratio >= 0.70:
                score = 30.0 + (ratio * 20.0)
                match_type = "fuzzy"
            else:
                score = 10.0
                match_type = "closest"
    else:
        score = 10.0
        match_type = "closest"

    # Behavioral Affinity Boost
    if preferred_games:
        for idx, pref_gid in enumerate(preferred_games[:4]):
            if gid_norm == pref_gid.lower().strip():
                # Steep boost for primary recent/preferred game
                boost_weight = [55.0, 35.0, 25.0, 15.0][idx]
                score += boost_weight
                break

    # Preferred Platform Boost
    if platform and candidate_platform and platform.lower() in candidate_platform.lower():
        score += 15.0

    return score, match_type


def suggest_search_candidates(
    q: str = "",
    game_id: str = "",
    preferred_games_raw: str = "",
    platform: str = "",
    realm: str = "",
    lang: str = "en",
    limit: int = 8,
) -> Dict[str, Any]:
    """Generates instant progressive suggestions with zero dead-ends and behavioral boost."""
    db = get_db()
    raw_query = (q or "").strip()
    norm_query, query_tokens = normalize_query_text(raw_query)

    preferred_games = [g.strip() for g in preferred_games_raw.split(",") if g.strip()]
    if not preferred_games:
        preferred_games = ["fc27", "gta-v", "cs2", "valorant"]

    # Resolve target game if passed or aliased
    target_game_id = game_id.lower().strip() if game_id else ""
    for alias, gid in GAME_ALIAS_MAP.items():
        if raw_query.lower() == alias or raw_query.lower().startswith(alias + " "):
            if not target_game_id:
                target_game_id = gid

    candidates: List[Dict[str, Any]] = []

    # 1. Games (from games table - 141 titles)
    games_sql = "SELECT game_id, name_en, name_fa, realm, genre, platforms FROM games WHERE 1=1"
    games_params: List[Any] = []
    if realm:
        games_sql += " AND realm = ?"
        games_params.append(realm.lower().strip())
    game_rows = [dict(r) for r in db.execute(games_sql, games_params).fetchall()]

    for g in game_rows:
        gid = g["game_id"]
        if target_game_id and gid != target_game_id:
            continue
        name = g["name_en"] if lang == "en" else g["name_fa"]
        platforms = g.get("platforms") or "pc"
        score, mtype = score_candidate(
            candidate_title=name,
            candidate_body=f"{gid} {g.get('genre','')} {g.get('realm','')}",
            candidate_game_id=gid,
            query_raw=raw_query,
            query_tokens=query_tokens,
            preferred_games=preferred_games,
            platform=platform,
            candidate_platform=str(platforms),
        )
        candidates.append({
            "id": f"game::{gid}",
            "title": name,
            "subtitle": f"{g.get('realm', 'game').capitalize()} · {g.get('genre', 'General').capitalize()}",
            "type": "game",
            "game_id": gid,
            "game_name": name,
            "score": score,
            "match_type": mtype,
            "badge": "Game Hub",
            "action_url": f"/game-database/{gid}/README.md",
        })

    # 2. Training Records (Tactics, Maps, QA)
    rec_sql = "SELECT game_id, layer, title, body FROM training_records WHERE 1=1"
    rec_params: List[Any] = []
    if target_game_id:
        rec_sql += " AND game_id = ?"
        rec_params.append(target_game_id)
    rec_sql += " ORDER BY updated_at DESC LIMIT 300"
    rec_rows = [dict(r) for r in db.execute(rec_sql, rec_params).fetchall()]

    for r in rec_rows:
        gid = r["game_id"]
        # Enforce strict isolation
        isolated = isolation.assert_isolated(gid, [r])
        if not isolated:
            continue
        it = isolated[0]
        layer = it.get("layer", "tactics")
        title = isolation.sanitize_en_text(it["title"]) if lang == "en" else it["title"]
        body = isolation.sanitize_en_text(it["body"]) if lang == "en" else it["body"]

        score, mtype = score_candidate(
            candidate_title=title,
            candidate_body=body,
            candidate_game_id=gid,
            query_raw=raw_query,
            query_tokens=query_tokens,
            preferred_games=preferred_games,
            platform=platform,
        )
        layer_badges = {
            "tactics": "Tactics & Mechanics",
            "maps": "Maps & Callouts",
            "qa": "Verified Q&A",
            "controls": "Controls",
        }
        candidates.append({
            "id": f"rec::{gid}::{layer}::{title[:24]}",
            "title": title,
            "subtitle": f"{gid.upper()} · {layer_badges.get(layer, layer.capitalize())}",
            "type": layer,
            "game_id": gid,
            "game_name": gid.upper(),
            "score": score,
            "match_type": mtype,
            "badge": layer_badges.get(layer, layer.capitalize()),
            "action_url": f"/game-database/{gid}/{layer if layer != 'tactics' else 'tricks'}.md",
        })

    # 3. Button Actions (from button_actions)
    btn_sql = "SELECT game_id, button_id, platform, label_en, normal_action_en, trial_behavior_en, combo_context_en FROM button_actions WHERE 1=1"
    btn_params: List[Any] = []
    if target_game_id:
        btn_sql += " AND game_id = ?"
        btn_params.append(target_game_id)
    if platform:
        btn_sql += " AND platform = ?"
        btn_params.append(platform.lower().strip())
    btn_sql += " LIMIT 200"
    btn_rows = [dict(b) for b in db.execute(btn_sql, btn_params).fetchall()]

    for b in btn_rows:
        gid = b["game_id"]
        isolated = isolation.assert_isolated(gid, [b])
        if not isolated:
            continue
        it = isolated[0]
        title = f"{it['platform'].upper()} {it['label_en']} — {it['normal_action_en'][:40]}"
        body = f"{it['trial_behavior_en']} {it['combo_context_en']}"
        score, mtype = score_candidate(
            candidate_title=title,
            candidate_body=body,
            candidate_game_id=gid,
            query_raw=raw_query,
            query_tokens=query_tokens,
            preferred_games=preferred_games,
            platform=platform,
            candidate_platform=it["platform"],
        )
        candidates.append({
            "id": f"btn::{gid}::{it['platform']}::{it['button_id']}",
            "title": title,
            "subtitle": f"{gid.upper()} · Controller Trainer ({it['platform'].upper()})",
            "type": "button",
            "game_id": gid,
            "game_name": gid.upper(),
            "score": score,
            "match_type": mtype,
            "badge": f"{it['platform'].upper()} Input",
            "action_url": f"/game-database/{gid}/buttons.md",
        })

    # Filter out empty scores and sort by score descending
    candidates.sort(key=lambda x: x["score"], reverse=True)

    # ZERO DEAD-END GUARANTEE:
    # If no candidate scored above threshold (e.g., random gibberish or empty match),
    # return the top closest candidates marked as match_type="closest"
    direct_matches = [c for c in candidates if c["match_type"] in ("exact", "prefix", "multi_token", "fuzzy")]
    narrowing_stage = "narrowed" if len(raw_query) >= 3 else "broad"

    final_suggestions: List[Dict[str, Any]] = []
    overall_match_type = "exact"

    if direct_matches:
        final_suggestions = direct_matches[:limit]
        overall_match_type = direct_matches[0]["match_type"]
    else:
        # Tier 4 Closest Match Fallback
        narrowing_stage = "closest"
        overall_match_type = "closest"
        # Take the top available candidates from preferred_games or highest relevance
        fallback_pool = candidates[:limit]
        for item in fallback_pool:
            item["match_type"] = "closest"
            item["badge"] = "Closest Match"
            final_suggestions.append(item)

    # Collect unique matched games in ranked order
    matched_game_ids: List[str] = []
    seen_gids = set()

    if raw_query:
        for s in final_suggestions:
            gid = s.get("game_id")
            if gid and gid not in seen_gids:
                seen_gids.add(gid)
                matched_game_ids.append(gid)

        # Also search directly in 141 games table for matching game names / IDs
        for g in game_rows:
            gid = g["game_id"]
            name = (g.get("name_en") or "").lower()
            if gid not in seen_gids and (raw_query.lower() in gid.lower() or raw_query.lower() in name):
                seen_gids.add(gid)
                matched_game_ids.append(gid)

        # If user preferred games match the active query, elevate them
        if preferred_games:
            elevated = [g for g in matched_game_ids if g in preferred_games]
            rest = [g for g in matched_game_ids if g not in preferred_games]
            matched_game_ids = elevated + rest
    else:
        # No query: default to user's preferred / flagship games
        matched_game_ids = [g for g in preferred_games if any(r["game_id"] == g for r in game_rows)]

    # Active Filter Suggestions based on top candidate
    suggested_game = final_suggestions[0]["game_id"] if final_suggestions else (preferred_games[0] if preferred_games else "fc27")
    suggested_layer = final_suggestions[0]["type"] if final_suggestions else "tactics"

    # Matched categories
    matched_categories = list(dict.fromkeys([s.get("type") for s in final_suggestions if s.get("type") in ("tactics", "controls", "maps", "qa")]))
    if not matched_categories:
        matched_categories = ["tactics", "controls", "maps", "qa"]

    return {
        "query": raw_query,
        "normalized_query": norm_query,
        "match_type": overall_match_type,
        "active_filters": {
            "suggested_game_id": suggested_game,
            "suggested_layer": suggested_layer,
            "suggested_platform": platform or "ps5",
            "matched_games": matched_game_ids[:12],
            "categories": matched_categories,
        },
        "suggestions": final_suggestions,
        "funnel": {
            "candidate_count": len(final_suggestions),
            "narrowing_stage": narrowing_stage,
        },
    }
