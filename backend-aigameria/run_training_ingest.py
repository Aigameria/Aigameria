"""Standalone training ingestion runner (called by sync timer + manually)."""
import json
import sys

sys.path.insert(0, "/opt/aigameria/backend-aigameria")
from app import config
from app.db import init_db
from app.training_ingest import ingest_source_db

init_db()
report = ingest_source_db()
print(json.dumps(report))
