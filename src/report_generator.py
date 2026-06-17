def _bullets(items: list[str]) -> str:
    if not items:
        return "- None identified."
    return "\n".join(f"- {item}" for item in items)


def analysis_to_markdown(analysis: dict) -> str:
    requirements_rows = []
    for item in analysis.get("requirements", []):
        requirements_rows.append(
            "| {requirement} | {importance} | {score} | {confidence} | {review} | {evidence} | {comment} |".format(
                requirement=str(item.get("requirement", "")).replace("|", "\\|"),
                importance=str(item.get("importance", "")).replace("|", "\\|"),
                score=item.get("score", ""),
                confidence=str(item.get("confidence", "")).replace("|", "\\|"),
                review=item.get("human_review_needed", ""),
                evidence=str(item.get("cv_evidence", "")).replace("|", "\\|"),
                comment=str(item.get("comment", "")).replace("|", "\\|"),
            )
        )

    questions = analysis.get("suggested_interview_questions", [])
    question_lines = [
        f"- {item.get('question', '')} Reason: {item.get('reason', '')}" for item in questions
    ]

    return f"""# AI Recruitment Screening Report

Human review notice: This tool supports human review. It does not make hiring decisions.

## Overall Match Score

{analysis.get("overall_match_score", "N/A")}/100

## Candidate Summary

{analysis.get("candidate_summary", "No summary provided.")}

## Requirements Evidence

| Requirement | Importance | Score | Confidence | Human Review Needed | CV Evidence | Comment |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(requirements_rows) if requirements_rows else "| No requirements returned |  |  |  |  |  |  |"}

## Matched Skills

{_bullets(analysis.get("matched_skills", []))}

## Missing or Weak Skills

{_bullets(analysis.get("missing_or_weak_skills", []))}

## Risk Flags

{_bullets(analysis.get("risk_flags", []))}

## Suggested Interview Questions

{chr(10).join(question_lines) if question_lines else "- None provided."}

## Responsible AI Notes

{_bullets(analysis.get("responsible_ai_notes", []))}
"""
