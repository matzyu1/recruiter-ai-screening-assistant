from src.demo_data import DEMO_CVS, DEMO_JOB_SETS
from src.scoring import score_cv


def _cv(name: str) -> dict:
    return next(item for item in DEMO_CVS if item["name"] == name)


def test_exact_match_scores_high_for_accountant_role():
    role = DEMO_JOB_SETS["Junior Accountant"]
    candidate = _cv("Maya Patel")

    result = score_cv(
        candidate_name=candidate["name"],
        cv_text=candidate["text"],
        role_name="Junior Accountant",
        must_have=role["must_have"],
        nice_to_have=role["nice_to_have"],
    )

    assert result["overall_match_score"] >= 90
    assert not result["missing_or_weak_skills"]


def test_darkhorse_mode_lifts_transferable_candidate():
    role = DEMO_JOB_SETS["Junior Operations Coordinator"]
    candidate = _cv("Sam Rivera")

    normal = score_cv(
        candidate_name=candidate["name"],
        cv_text=candidate["text"],
        role_name="Junior Operations Coordinator",
        must_have=role["must_have"],
        nice_to_have=role["nice_to_have"],
        darkhorse_mode=False,
    )
    darkhorse = score_cv(
        candidate_name=candidate["name"],
        cv_text=candidate["text"],
        role_name="Junior Operations Coordinator",
        must_have=role["must_have"],
        nice_to_have=role["nice_to_have"],
        darkhorse_mode=True,
    )

    assert darkhorse["overall_match_score"] > normal["overall_match_score"]
    assert darkhorse["darkhorse_signals"]
