#!/usr/bin/env python3
"""
Bulk Ingester for AIGAMERIA GitHub Game Data Hub ("Docs-as-Code").
Reads every `game-database/*/data.json` and bulk-upserts:
  - `buttons` -> `button_actions` table
  - `tricks`, `maps`, `qa` -> `training_records` table
Preserves strict football-isolation rules (isolation.py) and SHA-1 deduplication.
Completely idempotent: running twice adds 0 duplicates.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
DB_DIR = ROOT / "game-database"
BACKEND_DIR = ROOT / "backend-aigameria"

sys.path.insert(0, str(BACKEND_DIR))
from app import config, isolation
from app.db import get_db, init_db
from app.ingest_pipeline import (
    compute_button_dedupe,
    compute_training_dedupe,
    normalize_record,
)


def ingest_game_json(data: Dict[str, Any], now: str) -> Dict[str, int]:
    """Ingests buttons and layered training records for a single game."""
    counts = {
        "buttons_upserted": 0,
        "tricks_upserted": 0,
        "maps_upserted": 0,
        "qa_upserted": 0,
        "skipped_isolation": 0,
    }

    game_id = data.get("game_id", "").lower().strip()
    if not game_id:
        return counts

    db = get_db()
    is_football = isolation.is_football_game(game_id)

    # 0. Ingest / Upsert into games table
    is_football_flag = 1 if is_football else 0
    platforms_json = json.dumps(data.get("platforms", ["pc", "ps5", "xbox"]))
    try:
        db.execute("""
            INSERT INTO games (game_id, name_en, name_fa, realm, is_football, rating_label_en,
                               rating_value, stat_one_label_en, stat_one_value, stat_two_label_en,
                               stat_two_value, accent_color, genre, platforms)
            VALUES (?, ?, ?, ?, ?, 'Skill Ceiling', 9, 'Active Meta', 1, 'Pro Guides', 1,
                    '#00F2FE', ?, ?)
            ON CONFLICT(game_id) DO UPDATE SET
                name_en = excluded.name_en,
                realm = excluded.realm,
                genre = excluded.genre,
                is_football = excluded.is_football,
                platforms = excluded.platforms
        """, (
            game_id,
            data.get("game_name", game_id),
            data.get("game_name", game_id),
            data.get("realm", "story"),
            is_football_flag,
            data.get("genre", "action"),
            platforms_json,
        ))
    except Exception as e:
        print(f"Warning: could not upsert game {game_id} into games table: {e}", file=sys.stderr)

    # 1. Ingest Button Actions
    for b in data.get("buttons", []):
        btn_item = {
            "kind": "button_action",
            "game_id": game_id,
            "platform": b.get("platform", "ps5"),
            "button_id": b.get("button_id", ""),
            "label_en": b.get("label_en", ""),
            "label_fa": b.get("label_fa", ""),
            "normal_action_en": b.get("normal_action_en", ""),
            "normal_action_fa": b.get("normal_action_fa", ""),
            "trial_behavior_en": b.get("trial_behavior_en", ""),
            "trial_behavior_fa": b.get("trial_behavior_fa", ""),
            "combo_context_en": b.get("combo_context_en", ""),
            "combo_context_fa": b.get("combo_context_fa", ""),
            "timing_ms": int(b.get("timing_ms", 0)),
        }
        res = normalize_record(btn_item, now)
        if res.get("status") == "inserted":
            counts["buttons_upserted"] += 1
        elif res.get("reason") == "football_isolation_violation":
            counts["skipped_isolation"] += 1

    # 2. Ingest Multi-Layer Records (Tricks, Maps, QA)
    layers_map = [
        ("tricks", data.get("tricks", []), "tactics"),
        ("maps", data.get("maps", []), "maps"),
        ("qa", data.get("qa", []), "qa"),
    ]

    for layer_name, items, default_layer in layers_map:
        for it in items:
            layer = it.get("layer") or default_layer
            rec_item = {
                "game_id": game_id,
                "layer": layer,
                "title": it.get("title", ""),
                "body": it.get("body", ""),
                "genre": data.get("genre", "unknown"),
                "platforms": ["pc", "ps5", "xbox"],
                "source": "github_game_hub",
                "url": it.get("url", ""),
            }
            res = normalize_record(rec_item, now)
            if res.get("status") == "inserted":
                if layer_name == "tricks":
                    counts["tricks_upserted"] += 1
                elif layer_name == "maps":
                    counts["maps_upserted"] += 1
                elif layer_name == "qa":
                    counts["qa_upserted"] += 1
            elif res.get("reason") == "football_isolation_violation":
                counts["skipped_isolation"] += 1

    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description="AIGAMERIA Bulk GitHub Game Hub Ingester")
    parser.add_argument("--db-path", help="Optional override path to SQLite database")
    parser.add_argument("--game", help="Optional single game_id to ingest")
    parser.add_argument("--dry-run", action="store_true", help="Scan files without committing to DB")
    args = parser.parse_args()

    if args.db_path:
        config.DB_PATH = str(Path(args.db_path).resolve())

    init_db()
    now_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    json_files = sorted(DB_DIR.glob("*/data.json"))
    if args.game:
        json_files = [p for p in json_files if p.parent.name == args.game]

    if not json_files:
        print(f"No game data found in {DB_DIR}. Run scripts/build_github_game_hub.py first.", file=sys.stderr)
        return 1

    print(f"=== AIGAMERIA GITHUB GAME HUB BULK INGEST ===")
    print(f"Target DB:  {config.DB_PATH}")
    print(f"Game Files: {len(json_files)}")

    t0 = time.time()
    totals = {
        "games_processed": 0,
        "buttons_upserted": 0,
        "tricks_upserted": 0,
        "maps_upserted": 0,
        "qa_upserted": 0,
        "skipped_isolation": 0,
    }

    for p in json_files:
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            counts = ingest_game_json(d, now_iso)
            totals["games_processed"] += 1
            totals["buttons_upserted"] += counts["buttons_upserted"]
            totals["tricks_upserted"] += counts["tricks_upserted"]
            totals["maps_upserted"] += counts["maps_upserted"]
            totals["qa_upserted"] += counts["qa_upserted"]
            totals["skipped_isolation"] += counts["skipped_isolation"]
            print(
                f"  [{d.get('game_id', p.parent.name):<16}] "
                f"buttons={counts['buttons_upserted']:2d} | "
                f"tricks={counts['tricks_upserted']:2d} | "
                f"maps={counts['maps_upserted']:2d} | "
                f"qa={counts['qa_upserted']:2d}"
            )
        except Exception as e:
            print(f"Error ingesting {p}: {e}", file=sys.stderr)

    if not args.dry_run:
        get_db().commit()

    total_records = (
        totals["buttons_upserted"]
        + totals["tricks_upserted"]
        + totals["maps_upserted"]
        + totals["qa_upserted"]
    )
    print("\n=== INGESTION SUMMARY ===")
    print(f"Games Processed      : {totals['games_processed']}")
    print(f"Button Actions Upsert: {totals['buttons_upserted']}")
    print(f"Tricks / Tactics     : {totals['tricks_upserted']}")
    print(f"Maps & Callouts      : {totals['maps_upserted']}")
    print(f"Q&A & Troubleshooting: {totals['qa_upserted']}")
    print(f"Total Layer Entities : {total_records}")
    print(f"Isolation Discarded  : {totals['skipped_isolation']}")
    print(f"Elapsed Time         : {time.time() - t0:.2f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
