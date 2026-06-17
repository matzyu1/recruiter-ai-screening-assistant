DEFAULT_RUBRIC = """- 3 = Strong evidence that the requirement is met
- 2 = Some evidence that the requirement is met
- 1 = Weak or indirect evidence
- 0 = No clear evidence found"""


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def validate_required_text(text: str, label: str) -> str | None:
    if not text or not text.strip():
        return f"{label} is required. Paste text or upload a supported file."
    return None


def validate_file_extension(filename: str) -> bool:
    return any(filename.lower().endswith(extension) for extension in SUPPORTED_EXTENSIONS)


def validate_analysis_payload(payload: dict) -> None:
    required_keys = {
        "overall_match_score",
        "candidate_summary",
        "requirements",
        "matched_skills",
        "missing_or_weak_skills",
        "risk_flags",
        "suggested_interview_questions",
        "responsible_ai_notes",
    }
    missing_keys = required_keys.difference(payload)
    if missing_keys:
        raise ValueError(f"Missing keys: {', '.join(sorted(missing_keys))}")

    score = payload["overall_match_score"]
    if not isinstance(score, (int, float)) or not 0 <= score <= 100:
        raise ValueError("overall_match_score must be a number from 0 to 100")

    if not isinstance(payload["requirements"], list):
        raise ValueError("requirements must be a list")

    for index, requirement in enumerate(payload["requirements"], start=1):
        if not isinstance(requirement, dict):
            raise ValueError(f"Requirement {index} must be an object")
        for key in [
            "requirement",
            "importance",
            "cv_evidence",
            "score",
            "confidence",
            "human_review_needed",
            "comment",
        ]:
            if key not in requirement:
                raise ValueError(f"Requirement {index} is missing {key}")
