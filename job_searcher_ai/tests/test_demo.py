from pathlib import Path

import pytest

from job_searcher.matching.evidence import build_candidate_evidence
from job_searcher.schemas import UserProfile
from job_searcher.utils.text import collect_phrase_matches, phrase_count


def test_language_boundaries():
    languages = ["c", "c++", "c#"]
    assert collect_phrase_matches("Computer vision in C++ and C#.", languages) == languages[1:]
    assert phrase_count("computer vision in c/c++", "c") == 1


def test_duplicate_evidence_ignores_final_period():
    evidence = build_candidate_evidence(UserProfile(summary="Built Python services"), "Built Python services.")
    assert len(evidence) == 1


def test_example_and_edited_profile():
    testing = pytest.importorskip("streamlit.testing.v1")
    app = testing.AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=20)
    app.run()
    app.button[0].click().run()
    app.button[1].click().run()
    assert not app.exception
    assert app.metric[0].label == "Overall score"
    app.button[2].click().run()
    assert any(item.label.startswith("unsupported: I have deployed FastAPI") for item in app.expander)
    app.text_area(key="profile_text").set_value("Different candidate").run()
    assert not app.exception
    assert not app.metric
    app.button[2].click().run()
    assert "Run a match first" in app.warning[0].value
