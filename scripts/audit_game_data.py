#!/usr/bin/env python3
import sqlite3
import requests
import json
import sys

db_path = "/opt/aigameria/backend-aigameria/.data/aigameria_api.sqlite"
conn = sqlite3.connect(db_path)
cur = conn.cursor()

games = [r[0] for r in cur.execute("SELECT game_id FROM games ORDER BY game_id").fetchall()]
print(f"=== TOTAL CATALOG GAMES: {len(games)} ===")

layers = ["controls", "tactics", "maps", "glitch", "qa", "links", "puzzle"]

print("\n=== PER-GAME LAYER & BUTTON DISTRIBUTION ===")
print("%-18s | %-5s %-5s %-5s %-5s %-5s %-5s %-5s | %-5s | %-6s | %-6s | %-7s" % (
    "GAME_ID", "CONT", "TACT", "MAPS", "GLIT", "QA", "LINK", "PUZZ", "TOTAL", "TOPICS", "COMBOS", "BUTTONS"
))
print("-" * 100)

for g in games:
    counts = {}
    for l in layers:
        cnt = cur.execute("SELECT count(*) FROM training_records WHERE game_id=? AND layer=?", (g, l)).fetchone()[0]
        counts[l] = cnt
    tot = sum(counts.values())
    top_cnt = cur.execute("SELECT count(*) FROM topics WHERE game_id=?", (g,)).fetchone()[0]
    cmb_cnt = cur.execute("SELECT count(*) FROM combo_moves WHERE game_id=?", (g,)).fetchone()[0]
    btn_cnt = cur.execute("SELECT count(*) FROM button_actions WHERE game_id=?", (g,)).fetchone()[0]
    print("%-18s | %-5d %-5d %-5d %-5d %-5d %-5d %-5d | %-5d | %-6d | %-6d | %-7d" % (
        g, counts['controls'], counts['tactics'], counts['maps'], counts['glitch'],
        counts['qa'], counts['links'], counts['puzzle'], tot, top_cnt, cmb_cnt, btn_cnt
    ))

tot_records = cur.execute("SELECT count(*) FROM training_records").fetchone()[0]
tot_topics = cur.execute("SELECT count(*) FROM topics").fetchone()[0]
tot_combos = cur.execute("SELECT count(*) FROM combo_moves").fetchone()[0]
tot_buttons = cur.execute("SELECT count(*) FROM button_actions").fetchone()[0]
tot_puzzles = cur.execute("SELECT count(*) FROM puzzle_nodes").fetchone()[0]
tot_archives = cur.execute("SELECT count(*) FROM raw_ingest_archive").fetchone()[0]
print(f"\nTOTALS IN DB:")
print(f"  training_records    : {tot_records}")
print(f"  topics              : {tot_topics}")
print(f"  combo_moves         : {tot_combos}")
print(f"  button_actions      : {tot_buttons}")
print(f"  puzzle_nodes        : {tot_puzzles}")
print(f"  raw_ingest_archives : {tot_archives}")

print("\n=== LIVE /api/v1 ENDPOINT & SEARCH AUDIT ===")
base = "http://127.0.0.1:8090/api/v1"

# 1. Games catalog & Search
r = requests.get(f"{base}/games")
games_data = r.json()
print(f"GET /games -> Status {r.status_code}, total games returned: {games_data.get('data', {}).get('count')}")

rq = requests.get(f"{base}/games?q=gta")
gta_search = rq.json().get('data', {}).get('games', [])
print(f"GET /games?q=gta -> {len(gta_search)} matched game(s): {[g['game_id'] for g in gta_search]}")

# 2. Alias resolution checks
for alias in ("gta", "fifa-24", "apex-legends", "rdr2", "csgo", "ow2", "t8", "mc", "siege"):
    ra = requests.get(f"{base}/games/{alias}")
    resolved = ra.json().get('data', {}).get('game', {}).get('game_id') if ra.status_code == 200 else f"ERR_{ra.status_code}"
    print(f"  Alias lookup '/games/{alias}' -> resolved to: {resolved}")

# 3. Universal Search endpoint checks
search_queries = [
    "fifa",
    "gta",
    "cayo perico",
    "crosshair",
    "parry",
    "finesse",
    "superglide",
    "redstone",
    "drive impact",
]
print("\nUniversal Search API (/api/v1/search):")
for sq in search_queries:
    rs = requests.get(f"{base}/search?q={sq}")
    sdata = rs.json().get('data', {})
    counts = sdata.get('counts', {})
    print(f"  Search '{sq:<14}' -> Total hits: {counts.get('total', 0):2d} (games: {counts.get('games', 0)}, records: {counts.get('records', 0)}, topics: {counts.get('topics', 0)}, buttons: {counts.get('buttons', 0)})")

# 4. Button-to-action Trainer checks
print("\nGamepad Button Actions (/api/v1/gamepad/{game_id}):")
for gid in ("fifa", "gta-v", "cs2", "elden-ring", "nba2k", "apex", "fortnite", "tekken-8", "dota2", "minecraft", "cod-mobile"):
    rg = requests.get(f"{base}/gamepad/{gid}")
    gd = rg.json().get('data', {})
    btn_list = gd.get('buttons', [])
    combos_len = len(gd.get('combos', []))
    sample_btn = f"{btn_list[0]['button_id']}: {btn_list[0]['label']}" if btn_list else "None"
    print(f"  [{gid:<16}] buttons: {len(btn_list):2d} | combos: {combos_len} | sample: {sample_btn}")

# 5. Search Gap Tracker Audit
print("\nSearch-Gap Tracker (/api/v1/search/gaps):")
# Trigger a low-result search to ensure tracking works
requests.get(f"{base}/search?q=unreleased_game_xyz_query")
rgaps = requests.get(f"{base}/search/gaps")
gaps_data = rgaps.json().get('data', {})
print(f"  Status {rgaps.status_code} | Total distinct gaps: {gaps_data.get('total_distinct_gaps', 0)} | Unresolved gaps: {gaps_data.get('unresolved_gaps', 0)}")
for gap in gaps_data.get('gaps', [])[:5]:
    print(f"    - Query: '{gap.get('query')}' (category: {gap.get('category')}, hits: {gap.get('hit_count')}, lookups: {gap.get('lookup_count')})")
