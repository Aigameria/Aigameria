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

print("\n=== PER-GAME LAYER DISTRIBUTION ===")
print("%-18s | %-5s %-5s %-5s %-5s %-5s %-5s %-5s | %-5s | %-6s | %-6s" % (
    "GAME_ID", "CONT", "TACT", "MAPS", "GLIT", "QA", "LINK", "PUZZ", "TOTAL", "TOPICS", "COMBOS"
))
print("-" * 88)

for g in games:
    counts = {}
    for l in layers:
        cnt = cur.execute("SELECT count(*) FROM training_records WHERE game_id=? AND layer=?", (g, l)).fetchone()[0]
        counts[l] = cnt
    tot = sum(counts.values())
    top_cnt = cur.execute("SELECT count(*) FROM topics WHERE game_id=?", (g,)).fetchone()[0]
    cmb_cnt = cur.execute("SELECT count(*) FROM combo_moves WHERE game_id=?", (g,)).fetchone()[0]
    print("%-18s | %-5d %-5d %-5d %-5d %-5d %-5d %-5d | %-5d | %-6d | %-6d" % (
        g, counts['controls'], counts['tactics'], counts['maps'], counts['glitch'],
        counts['qa'], counts['links'], counts['puzzle'], tot, top_cnt, cmb_cnt
    ))

tot_records = cur.execute("SELECT count(*) FROM training_records").fetchone()[0]
tot_topics = cur.execute("SELECT count(*) FROM topics").fetchone()[0]
tot_combos = cur.execute("SELECT count(*) FROM combo_moves").fetchone()[0]
tot_puzzles = cur.execute("SELECT count(*) FROM puzzle_nodes").fetchone()[0]
print(f"\nTOTALS IN DB:")
print(f"  training_records : {tot_records}")
print(f"  topics           : {tot_topics}")
print(f"  combo_moves      : {tot_combos}")
print(f"  puzzle_nodes     : {tot_puzzles}")

print("\n=== LIVE /api/v1 ENDPOINT SAMPLES ===")
base = "http://127.0.0.1:8090/api/v1"

# 1. Games catalog
r = requests.get(f"{base}/games")
games_data = r.json()
print(f"GET /games -> Status {r.status_code}, total games returned: {games_data.get('data', {}).get('count')}")

# Test sample games across realms
test_games = [
    ("cs2", "crosshair-aim"),
    ("fc27", "high-press"),
    ("dota2", "lane-gank"),
    ("cyberpunk", "air-dash-combat"),
    ("apex", "superglide-launch"),
    ("nba2k", "horns-spacing"),
    ("elden-ring", "poise-break"),
    ("gta-v", "heist-assassinations"),
    ("starcraft", "macro-pacing"),
    ("rocket-league", "backpost-rotation"),
]

for gid, top_id in test_games:
    rt = requests.get(f"{base}/training/{gid}")
    td = rt.json()
    layer_counts = td.get('data', {}).get('counts_by_layer', {})
    total_records = len(td.get('data', {}).get('records', []))
    
    rc = requests.get(f"{base}/coach/{gid}/topics/{top_id}")
    cd = rc.json()
    tips_len = len(cd.get('data', {}).get('tips', []))
    
    rg = requests.get(f"{base}/gamepad/{gid}")
    gd = rg.json()
    combos_len = len(gd.get('data', {}).get('combos', []))
    
    rs = requests.get(f"{base}/stage/{gid}")
    sd = rs.json()
    stage_mode = sd.get('data', {}).get('stage', {}).get('mode') if sd.get('data', {}).get('stage') else None
    
    print(f"  [{gid:<14}] records: {total_records:3d} ({layer_counts}) | coach tips: {tips_len} | combos: {combos_len} | stage: {stage_mode}")
