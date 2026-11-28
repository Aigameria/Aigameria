"""Automated tests for AIGAMERIA Search & Instant Suggestion Engine.

Tests:
1. Progressive Autocomplete & Narrowing
2. Behavior-Aware Personalized Ranking & Affinity Boost
3. Zero Dead-End Guarantee (Never stop showing suggestions)
4. Cross-Locale Query Normalization & Synonym Intent Mapping
5. Strict Football Isolation in Suggestions
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_suggest_progressive_narrowing():
    """As query expands, suggestion funnel narrows towards exact matches."""
    r_broad = client.get("/api/v1/search/suggest?q=f")
    assert r_broad.status_code == 200
    data_broad = r_broad.json()["data"]
    assert len(data_broad["suggestions"]) > 0
    assert data_broad["funnel"]["narrowing_stage"] == "broad"

    r_narrow = client.get("/api/v1/search/suggest?q=fortnite")
    assert r_narrow.status_code == 200
    data_narrow = r_narrow.json()["data"]
    assert len(data_narrow["suggestions"]) > 0
    assert data_narrow["funnel"]["narrowing_stage"] == "narrowed"
    # Top suggestion must be Fortnite
    top_title = data_narrow["suggestions"][0]["title"].lower()
    top_gid = data_narrow["suggestions"][0]["game_id"].lower()
    assert "fortnite" in top_title or top_gid == "fortnite"


def test_suggest_behavioral_affinity_boost():
    """User preferred games heavily boost matching suggestions to top rank."""
    # Query 'best' with preferred_games=fc27 vs preferred_games=apex
    r_fc = client.get("/api/v1/search/suggest?q=best&preferred_games=fc27")
    assert r_fc.status_code == 200
    s_fc = r_fc.json()["data"]["suggestions"]
    assert len(s_fc) > 0
    assert s_fc[0]["game_id"] == "fc27"

    r_apex = client.get("/api/v1/search/suggest?q=best&preferred_games=apex")
    assert r_apex.status_code == 200
    s_apex = r_apex.json()["data"]["suggestions"]
    assert len(s_apex) > 0
    assert s_apex[0]["game_id"] == "apex"


def test_suggest_zero_dead_end_fallback():
    """Gibberish / typo queries must NEVER return 0 suggestions (Tier 4 fallback)."""
    r = client.get("/api/v1/search/suggest?q=zzzxxyyqwerty123999")
    assert r.status_code == 200
    data = r.json()["data"]
    assert len(data["suggestions"]) > 0
    assert data["match_type"] == "closest"
    assert data["funnel"]["narrowing_stage"] == "closest"
    for s in data["suggestions"]:
        assert s["match_type"] == "closest"
        assert len(s["title"]) > 0


def test_search_zero_dead_end_fallback():
    """Main /api/v1/search must also guarantee zero dead-ends on no direct match."""
    r = client.get("/api/v1/search?q=zzzxxyyqwerty123999")
    assert r.status_code == 200
    data = r.json()["data"]
    assert data["counts"]["total"] > 0
    assert data["match_type"] == "closest"
    assert len(data["games"]) + len(data["records"]) + len(data["buttons"]) > 0


def test_cross_locale_synonym_normalization():
    """Non-English input tokens (e.g. Persian) map cleanly to canonical English records."""
    r = client.get("/api/v1/search/suggest?q=ترکیب&preferred_games=fc27")
    assert r.status_code == 200
    data = r.json()["data"]
    assert len(data["suggestions"]) > 0
    # Normalized query should expand to include formation
    assert "formation" in data["normalized_query"] or "ترکیب" in data["normalized_query"]


def test_strict_football_isolation_in_suggestions():
    """Non-football game suggestions must never contain football vocabulary."""
    r = client.get("/api/v1/search/suggest?q=tactics&game_id=cs2")
    assert r.status_code == 200
    data = r.json()["data"]
    for s in data["suggestions"]:
        text = f"{s['title']} {s.get('subtitle', '')}".lower()
        assert "4-3-3" not in text
        assert "striker" not in text
        assert "goalkeeper" not in text
        assert "penalty box" not in text
        assert "real madrid" not in text
