"""SQLite storage (stdlib sqlite3). Metadata + text only — never video files."""
import sqlite3
import threading
from pathlib import Path

from . import config

_conn: sqlite3.Connection | None = None
_lock = threading.Lock()


def _connect() -> sqlite3.Connection:
    Path(config.DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(config.DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def get_db() -> sqlite3.Connection:
    global _conn
    with _lock:
        if _conn is None:
            _conn = _connect()
        return _conn


SCHEMA = """
CREATE TABLE IF NOT EXISTS games (
  game_id TEXT PRIMARY KEY,
  name_en TEXT NOT NULL,
  name_fa TEXT NOT NULL,
  realm TEXT NOT NULL,
  genre TEXT NOT NULL DEFAULT 'unknown',
  platforms TEXT NOT NULL DEFAULT '["pc"]',   -- JSON array: pc/ps5/xbox/ios/android/switch
  avatar_override TEXT,                        -- optional per-game .glb override
  is_football INTEGER NOT NULL DEFAULT 0,
  rating_label_en TEXT NOT NULL,
  rating_value INTEGER NOT NULL,
  stat_one_label_en TEXT NOT NULL,
  stat_one_value INTEGER NOT NULL,
  stat_two_label_en TEXT NOT NULL,
  stat_two_value INTEGER NOT NULL,
  accent_color TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS topics (
  dedupe_key TEXT PRIMARY KEY,
  game_id TEXT NOT NULL REFERENCES games(game_id),
  topic_id TEXT NOT NULL,
  label_en TEXT NOT NULL,
  label_fa TEXT NOT NULL,
  headline_en TEXT NOT NULL,
  headline_fa TEXT NOT NULL,
  tips_en TEXT NOT NULL,          -- JSON array
  tips_fa TEXT NOT NULL,          -- JSON array
  video_url TEXT NOT NULL,
  poster_url TEXT NOT NULL,
  stage_mode TEXT NOT NULL,
  stage_title TEXT NOT NULL,
  stage_subtitle TEXT NOT NULL,
  stage_markers TEXT NOT NULL,    -- JSON array
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS menu_items (
  id TEXT PRIMARY KEY,
  sort_order INTEGER NOT NULL DEFAULT 0,
  title_en TEXT NOT NULL,
  title_fa TEXT NOT NULL,
  subtitle_en TEXT NOT NULL DEFAULT '',
  subtitle_fa TEXT NOT NULL DEFAULT '',
  accent_hex TEXT NOT NULL DEFAULT '#38BDF8',
  badge_en TEXT NOT NULL DEFAULT '',
  badge_fa TEXT NOT NULL DEFAULT '',
  action TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS brand_meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS stream_cache (
  cache_key TEXT PRIMARY KEY,
  game_id TEXT NOT NULL,
  url TEXT NOT NULL,
  source TEXT NOT NULL,           -- direct | fallback
  expires_at INTEGER NOT NULL     -- unix seconds; TTL = 28800
);
CREATE TABLE IF NOT EXISTS combo_moves (
  dedupe_key TEXT PRIMARY KEY,
  game_id TEXT NOT NULL,
  skill_id TEXT NOT NULL,
  steps_en TEXT NOT NULL,         -- JSON array of button steps
  steps_fa TEXT NOT NULL,
  timing_ms INTEGER NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS button_actions (
  dedupe_key TEXT PRIMARY KEY,
  game_id TEXT NOT NULL REFERENCES games(game_id),
  button_id TEXT NOT NULL,         -- cross, circle, square, triangle, l1, r1, l2, r2, dpad_up, r3, l3
  platform TEXT NOT NULL DEFAULT 'ps5', -- ps5, xbox, pc, mobile
  label_en TEXT NOT NULL,          -- button label/name
  label_fa TEXT NOT NULL DEFAULT '',
  normal_action_en TEXT NOT NULL,  -- Standard in-game action
  normal_action_fa TEXT NOT NULL DEFAULT '',
  trial_behavior_en TEXT NOT NULL, -- Trainer/Trial mode reaction
  trial_behavior_fa TEXT NOT NULL DEFAULT '',
  combo_context_en TEXT NOT NULL DEFAULT '', -- Combo or advanced move context
  combo_context_fa TEXT NOT NULL DEFAULT '',
  timing_ms INTEGER NOT NULL DEFAULT 0,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS game_aliases (
  alias TEXT PRIMARY KEY,
  game_id TEXT NOT NULL REFERENCES games(game_id)
);
CREATE TABLE IF NOT EXISTS raw_ingest_archive (
  archive_id TEXT PRIMARY KEY,
  source TEXT NOT NULL,
  source_type TEXT NOT NULL DEFAULT 'pack',
  game_id TEXT,
  payload_json TEXT NOT NULL,
  checksum TEXT NOT NULL,
  record_count INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL,
  processed_at TEXT,
  status TEXT NOT NULL DEFAULT 'archived'
);
CREATE TABLE IF NOT EXISTS search_gaps (
  gap_id TEXT PRIMARY KEY,
  query TEXT NOT NULL,
  category TEXT NOT NULL DEFAULT 'all',  -- all | game | button | topic | record
  game_id_requested TEXT NOT NULL DEFAULT '',
  hit_count INTEGER NOT NULL DEFAULT 0,
  lookup_count INTEGER NOT NULL DEFAULT 1,
  last_searched_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS training_records (
  dedupe_key TEXT PRIMARY KEY,
  game_id TEXT NOT NULL,
  genre TEXT NOT NULL DEFAULT 'unknown',
  platforms TEXT NOT NULL DEFAULT '["pc"]',
  layer TEXT NOT NULL,             -- controls|tactics|maps|glitch|mechanic|qa|links
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  source TEXT NOT NULL DEFAULT 'knowledge_store',
  url TEXT,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ingest_state (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_training_game ON training_records(game_id, layer);
CREATE INDEX IF NOT EXISTS idx_topics_game ON topics(game_id);
CREATE INDEX IF NOT EXISTS idx_combo_game ON combo_moves(game_id);
CREATE INDEX IF NOT EXISTS idx_button_game ON button_actions(game_id, platform);
CREATE INDEX IF NOT EXISTS idx_alias_game ON game_aliases(game_id);
CREATE INDEX IF NOT EXISTS idx_raw_source ON raw_ingest_archive(source, status);
CREATE INDEX IF NOT EXISTS idx_raw_checksum ON raw_ingest_archive(checksum);
CREATE INDEX IF NOT EXISTS idx_gaps_count ON search_gaps(lookup_count DESC);
CREATE INDEX IF NOT EXISTS idx_gaps_query ON search_gaps(query);
CREATE INDEX IF NOT EXISTS idx_stream_game ON stream_cache(game_id);
CREATE INDEX IF NOT EXISTS idx_games_genre ON games(genre);
CREATE INDEX IF NOT EXISTS idx_games_realm ON games(realm);
"""


def init_db() -> None:
    get_db().executescript(SCHEMA)
    get_db().commit()
    migrate_schema()


def migrate_schema() -> None:
    """Additive column migrations for already-deployed databases."""
    # Ensure new tables
    get_db().executescript("""
    CREATE TABLE IF NOT EXISTS button_actions (
      dedupe_key TEXT PRIMARY KEY,
      game_id TEXT NOT NULL REFERENCES games(game_id),
      button_id TEXT NOT NULL,
      platform TEXT NOT NULL DEFAULT 'ps5',
      label_en TEXT NOT NULL,
      label_fa TEXT NOT NULL DEFAULT '',
      normal_action_en TEXT NOT NULL,
      normal_action_fa TEXT NOT NULL DEFAULT '',
      trial_behavior_en TEXT NOT NULL,
      trial_behavior_fa TEXT NOT NULL DEFAULT '',
      combo_context_en TEXT NOT NULL DEFAULT '',
      combo_context_fa TEXT NOT NULL DEFAULT '',
      timing_ms INTEGER NOT NULL DEFAULT 0,
      updated_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS game_aliases (
      alias TEXT PRIMARY KEY,
      game_id TEXT NOT NULL REFERENCES games(game_id)
    );
    CREATE TABLE IF NOT EXISTS raw_ingest_archive (
      archive_id TEXT PRIMARY KEY,
      source TEXT NOT NULL,
      source_type TEXT NOT NULL DEFAULT 'pack',
      game_id TEXT,
      payload_json TEXT NOT NULL,
      checksum TEXT NOT NULL,
      record_count INTEGER NOT NULL DEFAULT 0,
      created_at TEXT NOT NULL,
      processed_at TEXT,
      status TEXT NOT NULL DEFAULT 'archived'
    );
    CREATE TABLE IF NOT EXISTS search_gaps (
      gap_id TEXT PRIMARY KEY,
      query TEXT NOT NULL,
      category TEXT NOT NULL DEFAULT 'all',
      game_id_requested TEXT NOT NULL DEFAULT '',
      hit_count INTEGER NOT NULL DEFAULT 0,
      lookup_count INTEGER NOT NULL DEFAULT 1,
      last_searched_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS training_records (
      dedupe_key TEXT PRIMARY KEY,
      game_id TEXT NOT NULL,
      genre TEXT NOT NULL DEFAULT 'unknown',
      platforms TEXT NOT NULL DEFAULT '["pc"]',
      layer TEXT NOT NULL,
      title TEXT NOT NULL,
      body TEXT NOT NULL,
      source TEXT NOT NULL DEFAULT 'knowledge_store',
      url TEXT,
      updated_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS ingest_state (
      key TEXT PRIMARY KEY,
      value TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_training_game ON training_records(game_id, layer);
    CREATE INDEX IF NOT EXISTS idx_button_game ON button_actions(game_id, platform);
    CREATE INDEX IF NOT EXISTS idx_alias_game ON game_aliases(game_id);
    CREATE INDEX IF NOT EXISTS idx_raw_source ON raw_ingest_archive(source, status);
    CREATE INDEX IF NOT EXISTS idx_raw_checksum ON raw_ingest_archive(checksum);
    CREATE INDEX IF NOT EXISTS idx_gaps_count ON search_gaps(lookup_count DESC);
    CREATE INDEX IF NOT EXISTS idx_gaps_query ON search_gaps(query);
    """)

    cols = {r[1] for r in get_db().execute("PRAGMA table_info(games)").fetchall()}
    migrations = {
        "genre": "ALTER TABLE games ADD COLUMN genre TEXT NOT NULL DEFAULT 'unknown'",
        "platforms": "ALTER TABLE games ADD COLUMN platforms TEXT NOT NULL DEFAULT '[\"pc\"]'",
        "avatar_override": "ALTER TABLE games ADD COLUMN avatar_override TEXT",
    }
    for name, stmt in migrations.items():
        if name not in cols:
            try:
                get_db().execute(stmt)
            except Exception:
                pass  # raced by a concurrent worker; columns ensured below
    get_db().commit()


def reset_db() -> None:
    """Close and forget the cached connection (tests switch DB paths)."""
    global _conn
    with _lock:
        if _conn is not None:
            try:
                _conn.close()
            except Exception:
                pass
            _conn = None
