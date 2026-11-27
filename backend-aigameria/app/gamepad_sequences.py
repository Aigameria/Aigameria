"""API-served gamepad training sequences — zero hardcoded presets in the
frontend (v2.11 law).

The old scaffold shipped gamepad demo presets / default sequences as hardcoded
TS data; they were moved here (backend-owned) and are served per gameId via
/api/v1/gamepad in the `sequences` field the Controller Trainer SDK consumes.
Data originates from the repo's curated presets (3 PS5 presets + per-device
defaults for xbox / pc / ipad).

Seeding: a `gamepad_sequences` table keyed (game_id, device, slot) —
'preset:<n>' slots for PS5 demo presets, 'default' slot for each device.
"""
import json
import logging
from pathlib import Path
from typing import Any

from .db import get_db

log = logging.getLogger("aigameria.gamepad")

_SEED_PATH = Path(__file__).with_name("gamepad_seed.json")
SEED: dict[str, Any] = (
    json.loads(_SEED_PATH.read_text(encoding="utf-8"))
    if _SEED_PATH.exists() else {"ps5_presets": [], "default_sequences": {}}
)

DEVICE_ORDER = ("ps5", "xbox", "pc", "ipad")


def ensure_seeded() -> None:
    db = get_db()
    db.execute(
        "CREATE TABLE IF NOT EXISTS gamepad_sequences ("
        "game_id TEXT NOT NULL, device TEXT NOT NULL, slot TEXT NOT NULL, "
        "title TEXT NOT NULL, duration_ms INTEGER NOT NULL, events TEXT NOT NULL, "
        "PRIMARY KEY (game_id, device, slot))"
    )
    count = db.execute("SELECT COUNT(*) c FROM gamepad_sequences").fetchone()["c"]
    if count > 0:
        return
    games = [r["game_id"] for r in db.execute("SELECT game_id FROM games").fetchall()]
    for game_id in games:
        for i, preset in enumerate(SEED.get("ps5_presets", [])):
            seq = preset.get("sequence", {})
            db.execute(
                "INSERT OR IGNORE INTO gamepad_sequences "
                "(game_id, device, slot, title, duration_ms, events) VALUES (?,?,?,?,?,?)",
                (
                    game_id,
                    "ps5",
                    f"preset:{i}",
                    seq.get("title", ""),
                    seq.get("duration_ms", 0),
                    json.dumps(seq.get("events", []), ensure_ascii=False),
                ),
            )
        for device in DEVICE_ORDER:
            seq = SEED.get("default_sequences", {}).get(device)
            if not seq:
                continue
            db.execute(
                "INSERT OR IGNORE INTO gamepad_sequences "
                "(game_id, device, slot, title, duration_ms, events) VALUES (?,?,?,?,?,?)",
                (
                    game_id,
                    device,
                    "default",
                    seq.get("title", ""),
                    seq.get("duration_ms", 0),
                    json.dumps(seq.get("events", []), ensure_ascii=False),
                ),
            )
    db.commit()


def sequences_for(game_id: str, lang: str = "en") -> dict[str, Any] | None:
    """Per-device training sequences for the Controller Trainer SDK."""
    ensure_seeded()
    db = get_db()
    rows = db.execute(
        "SELECT device, slot, title, duration_ms, events FROM gamepad_sequences WHERE game_id = ?",
        (game_id,),
    ).fetchall()
    if not rows:
        return None
    out: dict[str, Any] = {}
    chosen_slot: dict[str, str] = {}
    for r in rows:
        # first preset (preset:0) wins for ps5; otherwise the 'default' slot
        if r["slot"] == "default" or r["device"] not in chosen_slot:
            if r["slot"] != "default" and r["slot"] != "preset:0" and r["device"] in chosen_slot:
                continue
            chosen_slot[r["device"]] = r["slot"]
            out[r["device"]] = {
                "title": r["title"],
                "duration_ms": r["duration_ms"],
                "events": json.loads(r["events"]),
            }
    # ps5 must prefer preset:0 when present
    ps5_preset0 = next((r for r in rows if r["device"] == "ps5" and r["slot"] == "preset:0"), None)
    if ps5_preset0:
        out["ps5"] = {
            "title": ps5_preset0["title"],
            "duration_ms": ps5_preset0["duration_ms"],
            "events": json.loads(ps5_preset0["events"]),
        }
    return out if out else None
