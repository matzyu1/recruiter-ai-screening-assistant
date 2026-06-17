DEMO_ANALYSIS = {
    "overall_match_score": 82,
    "candidate_summary": (
        "The candidate shows strong evidence for a junior AI automation role, with practical "
        "experience in Python, pandas, Streamlit, OpenAI API workflows, prompt design, pytest, "
        "and stakeholder communication. Human review should confirm the depth of commercial "
        "delivery experience and SQL usage."
    ),
    "requirements": [
        {
            "requirement": "Experience with Python for automation or data analysis.",
            "importance": "must-have",
            "cv_evidence": (
                "The CV states experience building Python automation tools and a Streamlit "
                "tool that summarised support tickets and exported structured CSV reports."
            ),
            "score": 3,
            "confidence": "high",
            "human_review_needed": False,
            "comment": "Strong direct evidence of Python use in automation and analysis contexts.",
        },
        {
            "requirement": "Ability to use pandas for data cleaning and reporting.",
            "importance": "must-have",
            "cv_evidence": (
                "The CV lists pandas as a skill and says the candidate used pandas to clean "
                "operational data and identify process bottlenecks."
            ),
            "score": 3,
            "confidence": "high",
            "human_review_needed": False,
            "comment": "The CV gives direct evidence of pandas usage for operational reporting.",
        },
        {
            "requirement": "Familiarity with LLMs, prompt design, or OpenAI API workflows.",
            "importance": "must-have",
            "cv_evidence": (
                "The CV lists OpenAI API prompt design and JSON-based outputs, and describes "
                "writing prompt templates for evidence-backed summaries."
            ),
            "score": 3,
            "confidence": "high",
            "human_review_needed": False,
            "comment": "Strong evidence of LLM workflow design and structured output prompting.",
        },
        {
            "requirement": "Ability to build simple user-facing tools or dashboards.",
            "importance": "must-have",
            "cv_evidence": (
                "The CV describes building a Streamlit tool and lists Streamlit dashboards "
                "in the candidate summary."
            ),
            "score": 3,
            "confidence": "high",
            "human_review_needed": False,
            "comment": "Direct evidence of building lightweight user-facing tools.",
        },
        {
            "requirement": "Clear written communication and documentation skills.",
            "importance": "must-have",
            "cv_evidence": (
                "The CV lists workflow documentation and stakeholder communication, and says "
                "the candidate presented findings to non-technical stakeholders."
            ),
            "score": 2,
            "confidence": "medium",
            "human_review_needed": True,
            "comment": "There is good evidence, but work samples or interview probing would help confirm quality.",
        },
        {
            "requirement": "Nice to have: experience with testing, Streamlit, or workflow automation.",
            "importance": "nice-to-have",
            "cv_evidence": (
                "The CV lists basic testing with pytest, Streamlit, and workflow automation projects."
            ),
            "score": 3,
            "confidence": "high",
            "human_review_needed": False,
            "comment": "The candidate appears to meet several nice-to-have areas.",
        },
        {
            "requirement": "Ability to use SQL.",
            "importance": "unclear",
            "cv_evidence": "The CV lists SQL as a skill but does not describe a specific SQL project.",
            "score": 1,
            "confidence": "medium",
            "human_review_needed": True,
            "comment": "SQL is mentioned, but there is limited evidence of applied use.",
        },
    ],
    "matched_skills": [
        "Python",
        "pandas",
        "Streamlit",
        "OpenAI API",
        "Prompt design",
        "JSON-based AI outputs",
        "pytest",
        "Stakeholder communication",
        "Workflow documentation",
    ],
    "missing_or_weak_skills": [
        "Specific SQL project evidence",
        "Depth of commercial delivery ownership",
        "Quantified business impact",
    ],
    "risk_flags": [
        "Some experience appears internship or project-based, so depth should be confirmed.",
        "SQL is listed but not supported by detailed project evidence.",
        "Business impact metrics are limited in the CV.",
    ],
    "suggested_interview_questions": [
        {
            "question": "Can you walk through the Streamlit support-ticket tool you built?",
            "reason": "Confirms hands-on delivery, user workflow thinking, and implementation depth.",
        },
        {
            "question": "How did you design and test prompts for evidence-backed summaries?",
            "reason": "Checks practical understanding of prompt design, reliability, and responsible AI controls.",
        },
        {
            "question": "Describe a time you used pandas to clean operational data. What changed because of your analysis?",
            "reason": "Validates data analysis experience and the candidate's ability to link work to outcomes.",
        },
        {
            "question": "What SQL tasks have you completed beyond listing SQL as a skill?",
            "reason": "Clarifies a weaker evidence area that requires human review.",
        },
    ],
    "responsible_ai_notes": [
        "This is a demonstration analysis generated from sample data, not a real hiring decision.",
        "The output should support human review only and should not be used as an automated decision.",
        "Scores are based only on the supplied CV and job description evidence.",
        "Unclear or weakly evidenced areas are marked for human review.",
        "Protected characteristics must not be inferred or considered.",
    ],
}


def get_demo_analysis() -> dict:
    return DEMO_ANALYSIS.copy()
