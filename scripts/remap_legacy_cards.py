#!/usr/bin/env python3
"""Remap legacy archive game slugs in training_records to canonical catalog game_ids.

Maps:
  gta -> gta-v (207+ cards)
  apex-legends -> apex
  cyberpunk-2077 -> cyberpunk
  league-of-legends -> lol
  pubg-battlegrounds -> pubg
  red-dead-redemption-2 -> red-dead
  genshin-impact -> genshin
  call-of-duty-modern-warfare-4-warzone-hq -> warzone
  ea-sports-fc-27-and-ea-sports-fc-26 -> fc27
  elden-ring-nightreign -> elden-ring

Re-computes dedupe_key with SHA-1 hash, checks isolation rules, and updates
in place idempotently.
"""
import argparse
import hashlib
import re
import sqlite3
import sys
from pathlib import Path

SLUG_MAP = {
    "gta": "gta-v",
    "apex-legends": "apex",
    "cyberpunk-2077": "cyberpunk",
    "league-of-legends": "lol",
    "pubg-battlegrounds": "pubg",
    "red-dead-redemption-2": "red-dead",
    "genshin-impact": "genshin",
    "call-of-duty-modern-warfare-4-warzone-hq": "warzone",
    "ea-sports-fc-27-and-ea-sports-fc-26": "fc27",
    "elden-ring-nightreign": "elden-ring",
}

FOOTBALL_MARKER_RX = re.compile(
    r"4-3-3|4-2-3-1|real madrid|mbapp|vinicius|bellingham|haland|haaland|finesse|"
    r"goalkeeper|fullback|winger|striker|penalt", re.I,
)

FOOTBALL_GAMES = {"fc27", "efootball", "fifa"}

def dedupe(game_id: str, layer: str, title: str, body: str) -> str:
    h = hashlib.sha1(f"{game_id}::{layer}::{title}::{body[:300]}".encode("utf-8", "replace")).hexdigest()
    return f"{game_id}::{layer}::{h[:16]}"

def remap_database(db_path: str) -> dict[str, int]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    stats = {}
    total_remapped = 0

    for old_slug, new_slug in SLUG_MAP.items():
        rows = cur.execute(
            "SELECT dedupe_key, game_id, genre, platforms, layer, title, body, source, url, updated_at "
            "FROM training_records WHERE game_id = ?",
            (old_slug,)
        ).fetchall()

        if not rows:
            continue

        remapped_for_game = 0
        for r in rows:
            title = r["title"] or ""
            body = r["body"] or ""
            layer = r["layer"] or "qa"

            # Isolation check
            if new_slug not in FOOTBALL_GAMES:
                if FOOTBALL_MARKER_RX.search(f"{title} {body}"):
                    continue

            new_key = dedupe(new_slug, layer, title, body)
            
            # Insert new record with target game_id
            cur.execute(
                """INSERT INTO training_records (
                    dedupe_key, game_id, genre, platforms, layer, title, body, source, url, updated_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(dedupe_key) DO UPDATE SET
                    title=excluded.title, body=excluded.body, updated_at=excluded.updated_at""",
                (
                    new_key, new_slug, r["genre"] or "unknown", r["platforms"] or '["pc"]',
                    layer, title, body, r["source"] or "legacy_archive", r["url"] or "", r["updated_at"]
                )
            )
            # Delete old row if key changed
            if r["dedupe_key"] != new_key:
                cur.execute("DELETE FROM training_records WHERE dedupe_key = ?", (r["dedupe_key"],))
            
            remapped_for_game += 1
            total_remapped += 1

        stats[f"{old_slug} -> {new_slug}"] = remapped_for_game

    conn.commit()
    conn.close()
    return stats

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, help="Path to SQLite database")
    args = ap.parse_args()

    p = Path(args.db)
    if not p.exists():
        print(f"Error: Database {p} does not exist", file=sys.stderr)
        sys.exit(1)

    print(f"Remapping legacy cards in {p}...")
    stats = remap_database(str(p))
    for k, v in stats.items():
        print(f"  {k}: {v} cards")
    print(f"[OK] Total remapped: {sum(stats.values())} cards")

if __name__ == "__main__":
    main()
