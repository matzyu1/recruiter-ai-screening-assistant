from __future__ import annotations

import re
from copy import deepcopy


def split_requirements(raw_text: str) -> list[str]:
    lines = [line.strip(" -\t") for line in raw_text.splitlines()]
    return [line for line in lines if line]


def _normalise(text: str) -> str:
    return re.sub(r"[^a-z0-9+/#. ]+", " ", text.lower())


def _matched(requirement: str, cv_text: str) -> bool:
    requirement_norm = _normalise(requirement)
    cv_norm = _normalise(cv_text)

    aliases = {
        "accounting degree or aat level 3": ["accounting graduate", "accounting degree", "aat level 3"],
        "clear communication": ["clear communication", "stakeholder updates", "communication"],
        "data visualisation": ["data visualisation", "dashboards", "dashboard"],
        "stakeholder coordination": ["stakeholder coordination", "coordinated stakeholders"],
        "process documentation": ["process documentation", "documented processes", "documentation"],
        "lean process improvement": ["lean process improvement", "process improvement"],
        "month-end reporting": ["month-end reporting", "month end reporting"],
    }

    phrases = aliases.get(requirement_norm, [requirement_norm])
    return any(phrase in cv_norm for phrase in phrases)


def _evidence(requirement: str, cv_text: str) -> str:
    sentences = re.split(r"(?<=[.!?])\s+|\n+", cv_text)
    for sentence in sentences:
        if _matched(requirement, sentence):
            return sentence.strip()
    return "No clear evidence found"


def _strength_bonus(cv_text: str) -> tuple[int, list[str]]:
    cv_norm = _normalise(cv_text)
    signals = {
        "excellent projects": ["excellent final project", "project"],
        "volunteering": ["volunteer", "food-bank"],
        "automation": ["automated", "automation", "power automate"],
        "leadership or coordination": ["led", "coordinated", "managed"],
        "dashboard building": ["dashboard", "tableau", "power bi"],
    }
    found = [label for label, terms in signals.items() if any(term in cv_norm for term in terms)]
    return min(len(found) * 4, 20), found


def score_cv(
    candidate_name: str,
    cv_text: str,
    role_name: str,
    must_have: list[str],
    nice_to_have: list[str],
    darkhorse_mode: bool = False,
) -> dict:
    must_hits = [item for item in must_have if _matched(item, cv_text)]
    nice_hits = [item for item in nice_to_have if _matched(item, cv_text)]
    must_ratio = len(must_hits) / max(len(must_have), 1)
    nice_ratio = len(nice_hits) / max(len(nice_to_have), 1)
    bonus, bonus_signals = _strength_bonus(cv_text)

    if darkhorse_mode:
        score = round((must_ratio * 50) + (nice_ratio * 30) + bonus)
        scoring_mode = "darkhorse"
    else:
        score = round((must_ratio * 70) + (nice_ratio * 15) + min(bonus, 6))
        if must_ratio < 0.4:
            score = min(score, 45)
        elif must_ratio < 0.6:
            score = min(score, 58)
        elif must_ratio < 0.8:
            score = min(score, 68)
        elif must_ratio == 1 and nice_ratio >= 0.8:
            score = max(score, 92)
        scoring_mode = "normal"

    requirements = []
    breakdown = {}
    for item in must_have:
        matched = item in must_hits
        breakdown[item] = 3 if matched else 0
        requirements.append(
            {
                "requirement": item,
                "importance": "must-have",
                "cv_evidence": _evidence(item, cv_text),
                "score": 3 if matched else 0,
                "confidence": "high" if matched else "medium",
                "human_review_needed": not matched,
                "comment": "Direct evidence found." if matched else "Must-have evidence is missing or unclear.",
            }
        )

    for item in nice_to_have:
        matched = item in nice_hits
        breakdown[item] = 3 if matched else 0
        requirements.append(
            {
                "requirement": item,
                "importance": "nice-to-have",
                "cv_evidence": _evidence(item, cv_text),
                "score": 3 if matched else 0,
                "confidence": "high" if matched else "medium",
                "human_review_needed": False if matched else True,
                "comment": "Nice-to-have evidence found." if matched else "No clear nice-to-have evidence found.",
            }
        )

    missing_must = [item for item in must_have if item not in must_hits]
    missing_nice = [item for item in nice_to_have if item not in nice_hits]
    risk_flags = []
    if missing_must:
        risk_flags.append(f"Missing or unclear must-have evidence: {', '.join(missing_must[:3])}.")
    if not darkhorse_mode and must_ratio < 0.6:
        risk_flags.append("Normal mode caps candidates who miss several must-have requirements.")
    if darkhorse_mode and bonus_signals:
        risk_flags.append("Darkhorse mode lifted the score because of transferable strengths.")

    return {
        "candidate_name": candidate_name,
        "role_name": role_name,
        "scoring_mode": scoring_mode,
        "overall_match_score": max(0, min(score, 100)),
        "candidate_summary": (
            f"{candidate_name} matched {len(must_hits)} of {len(must_have)} must-have requirements "
            f"and {len(nice_hits)} of {len(nice_to_have)} nice-to-have requirements for {role_name}. "
            f"Scored using {scoring_mode} mode."
        ),
        "requirements": requirements,
        "breakdown_scores": breakdown,
        "matched_skills": must_hits + nice_hits,
        "missing_or_weak_skills": missing_must + missing_nice,
        "risk_flags": risk_flags or ["No major evidence gaps identified from the supplied CV text."],
        "suggested_interview_questions": [
            {
                "question": f"Can you give a concrete example of your experience with {item}?",
                "reason": "Validate depth and recency of evidence.",
            }
            for item in (missing_must[:2] or must_hits[:2])
        ],
        "responsible_ai_notes": [
            "This tool supports human review and does not make hiring decisions.",
            "Scores are based only on the provided CV text and selected requirements.",
            "Protected characteristics must not be inferred or considered.",
            "Human review is required for missing, unclear, or transferable evidence.",
        ],
        "darkhorse_signals": bonus_signals,
    }


def clone_result(result: dict) -> dict:
    return deepcopy(result)
