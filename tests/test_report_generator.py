from src.report_generator import analysis_to_markdown


def test_report_generation_contains_key_sections():
    analysis = {
        "overall_match_score": 78,
        "candidate_summary": "Candidate has relevant junior AI workflow experience.",
        "requirements": [
            {
                "requirement": "Python",
                "importance": "must-have",
                "cv_evidence": "Built Python automation tools.",
                "score": 3,
                "confidence": "high",
                "human_review_needed": False,
                "comment": "Strong evidence.",
            }
        ],
        "matched_skills": ["Python"],
        "missing_or_weak_skills": ["SQL"],
        "risk_flags": ["Commercial impact unclear"],
        "suggested_interview_questions": [
            {"question": "Describe your Streamlit project.", "reason": "Validate depth."}
        ],
        "responsible_ai_notes": ["Human review is required."],
    }

    report = analysis_to_markdown(analysis)

    assert "# AI Recruitment Screening Report" in report
    assert "## Requirements Evidence" in report
    assert "## Responsible AI Notes" in report
