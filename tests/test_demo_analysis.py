from src.demo_analysis import get_demo_analysis
from src.validators import validate_analysis_payload


def test_demo_analysis_matches_expected_schema():
    analysis = get_demo_analysis()

    validate_analysis_payload(analysis)
    assert analysis["overall_match_score"] > 0
    assert analysis["requirements"]
    assert "demo" in " ".join(analysis["responsible_ai_notes"]).lower()
