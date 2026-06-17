import json
from html import escape

import pandas as pd
import streamlit as st

from src.demo_data import DEMO_CVS, DEMO_JOB_SETS
from src.report_generator import analysis_to_markdown
from src.scoring import score_cv
from src.validators import validate_analysis_payload


st.set_page_config(
    page_title="AI Recruitment Screening Assistant",
    page_icon=":mag:",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def apply_page_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700;800&family=Sora:wght@600;700;800&display=swap');

        :root {
            --ink: #17202a;
            --muted: #667085;
            --paper: #f6f3ec;
            --surface: #fffdfa;
            --line: #ded6c9;
            --teal: #176c6a;
            --blue: #285f94;
            --amber: #9c6413;
            --red: #a04444;
            --green-soft: #e5f4ef;
            --blue-soft: #e8f0f8;
            --amber-soft: #fff3d7;
            --red-soft: #fae8e8;
            --shadow: 0 18px 45px rgba(37, 46, 58, 0.08);
        }

        .stApp {
            background:
                linear-gradient(135deg, rgba(23, 108, 106, 0.08), transparent 24rem),
                linear-gradient(180deg, #fbfaf6 0%, var(--paper) 100%);
            color: var(--ink);
            font-family: "Fira Sans", sans-serif;
        }

        section[data-testid="stSidebar"] {
            display: none;
        }

        .main .block-container,
        div[data-testid="stMainBlockContainer"] {
            max-width: 1040px;
            padding: 1.2rem 1.4rem 3rem;
            margin-left: auto;
            margin-right: auto;
        }

        h1, h2, h3 {
            font-family: "Sora", sans-serif;
            letter-spacing: 0;
        }

        .hero {
            padding: 1.25rem 0 0.75rem;
            border-bottom: 1px solid var(--line);
            margin-bottom: 1rem;
        }

        .hero h1 {
            margin: 0;
            font-size: clamp(2.2rem, 4.8vw, 4.2rem);
            line-height: 1;
        }

        .hero h2 {
            margin: 0.55rem 0 0;
            font-size: clamp(1rem, 2vw, 1.45rem);
            color: var(--blue);
        }

        .hero p {
            max-width: 850px;
            margin: 0.75rem 0 0;
            color: var(--muted);
            font-size: 1.03rem;
            line-height: 1.55;
        }

        .badge-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-top: 1rem;
        }

        .badge {
            display: inline-flex;
            align-items: center;
            min-height: 30px;
            padding: 0.28rem 0.68rem;
            border: 1px solid var(--line);
            border-radius: 999px;
            background: rgba(255,255,255,0.78);
            color: var(--ink);
            font-weight: 800;
            font-size: 0.8rem;
            box-shadow: 0 5px 14px rgba(37, 46, 58, 0.05);
        }

        .small-muted {
            color: var(--muted);
            font-size: 0.92rem;
            line-height: 1.45;
        }

        .workflow {
            display: grid;
            grid-template-columns: repeat(6, minmax(0, 1fr));
            gap: 0.6rem;
            margin: 1rem 0 1.1rem;
        }

        .step {
            min-height: 96px;
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
            padding: 0.72rem;
            box-shadow: var(--shadow);
        }

        .step span {
            display: block;
            color: var(--teal);
            font-size: 0.75rem;
            font-weight: 900;
            text-transform: uppercase;
        }

        .step strong {
            display: block;
            margin-top: 0.25rem;
            line-height: 1.2;
        }

        .panel {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: rgba(255,255,255,0.82);
            padding: 1rem;
            box-shadow: var(--shadow);
        }

        .callout {
            border-left: 4px solid var(--teal);
            background: var(--green-soft);
            border-radius: 8px;
            padding: 0.85rem 1rem;
            margin: 0.65rem 0 1rem;
            color: var(--ink);
            font-weight: 700;
        }

        .snapshot {
            display: grid;
            grid-template-columns: repeat(6, minmax(0, 1fr));
            gap: 0.65rem;
            margin: 0.7rem 0 1rem;
        }

        .metric-card {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
            padding: 0.8rem;
            min-height: 104px;
        }

        .metric-card span {
            display: block;
            color: var(--muted);
            font-size: 0.72rem;
            font-weight: 900;
            text-transform: uppercase;
        }

        .metric-card strong {
            display: block;
            margin-top: 0.25rem;
            font-size: 1rem;
            line-height: 1.18;
            overflow-wrap: anywhere;
        }

        .score-card strong {
            font-size: 2rem;
            color: var(--teal);
        }

        .mini-list {
            margin: 0.3rem 0 0;
            padding-left: 1.1rem;
            color: var(--muted);
        }

        .saved-card {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
            padding: 0.75rem;
            margin-bottom: 0.55rem;
        }

        .saved-card strong {
            display: block;
        }

        .saved-card small {
            color: var(--muted);
            font-weight: 700;
        }

        .concept-grid, .case-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 0.75rem;
            margin-top: 0.7rem;
        }

        .concept-card, .case-card {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
            padding: 0.9rem;
        }

        .concept-card h4, .case-card h4 {
            margin: 0 0 0.35rem;
            font-family: "Sora", sans-serif;
        }

        .concept-card p, .case-card p {
            margin: 0;
            color: var(--muted);
            line-height: 1.45;
        }

        .status-matched {
            color: #12614a;
            font-weight: 900;
        }

        .status-partial {
            color: var(--amber);
            font-weight: 900;
        }

        .status-missing {
            color: var(--red);
            font-weight: 900;
        }

        [data-testid="stMetric"] {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
            padding: 0.75rem;
        }

        .stButton button,
        .stDownloadButton button {
            border-radius: 8px;
            border: 1px solid var(--teal);
            min-height: 42px;
            font-weight: 800;
            white-space: nowrap;
        }

        .stButton button *,
        .stDownloadButton button * {
            white-space: nowrap;
        }

        .stButton button[kind="primary"] {
            background: var(--teal);
        }

        div[data-testid="stSelectbox"] > label {
            font-weight: 800;
            color: var(--ink);
        }

        div[data-testid="stSelectbox"],
        div[data-testid="stSelectbox"] *,
        div[data-baseweb="popover"] [role="option"],
        div[data-baseweb="popover"] [role="listbox"] * {
            cursor: pointer !important;
        }

        div[data-testid="stSelectbox"] input {
            caret-color: transparent !important;
            cursor: pointer !important;
        }

        .input-card {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: rgba(255,255,255,0.82);
            padding: 1rem;
            box-shadow: var(--shadow);
        }

        .input-card + .input-card {
            margin-top: 0.8rem;
        }

        .input-card h4 {
            margin: 0 0 0.55rem;
            font-family: "Sora", sans-serif;
        }

        [data-testid="stExpander"] {
            border-color: var(--line);
            border-radius: 8px;
            background: var(--surface);
        }

        @media (max-width: 1000px) {
            .workflow,
            .snapshot {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }

            .concept-grid,
            .case-grid {
                grid-template-columns: 1fr;
            }
        }

        @media (max-width: 640px) {
            .workflow,
            .snapshot {
                grid-template-columns: 1fr;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def ensure_state() -> None:
    st.session_state.setdefault("saved_results", [])
    st.session_state.setdefault("current_analysis", None)
    st.session_state.setdefault("current_cv_source", "")
    st.session_state.setdefault("criteria_role", None)
    st.session_state.setdefault("must_have_skills", [])
    st.session_state.setdefault("nice_to_have_skills", [])
    st.session_state.setdefault("recruiter_notes", {})
    st.session_state.setdefault("save_candidate_notice", False)


def demo_cv_lookup() -> dict[str, dict]:
    return {item["name"]: item for item in DEMO_CVS}


def sync_role_criteria(selected_role: str) -> None:
    if st.session_state.criteria_role == selected_role:
        return
    role_data = DEMO_JOB_SETS[selected_role]
    st.session_state.criteria_role = selected_role
    st.session_state.must_have_skills = role_data["must_have"].copy()
    st.session_state.nice_to_have_skills = role_data["nice_to_have"].copy()


def split_requirements(raw_text: str) -> list[str]:
    return [line.strip(" -\t") for line in raw_text.splitlines() if line.strip(" -\t")]


def requirement_status(item: dict) -> str:
    score = int(item.get("score", 0))
    evidence = str(item.get("cv_evidence", ""))
    if score >= 3:
        return "matched"
    if score > 0 or ("No clear evidence found" not in evidence and evidence.strip()):
        return "partial"
    return "missing"


def fit_category(analysis: dict) -> str:
    score = int(analysis.get("overall_match_score", 0))
    missing = missing_criteria_count(analysis)
    if score >= 80 and missing == 0:
        return "Strong evidence"
    if score >= 55:
        return "Partial evidence"
    return "Needs review"


def strongest_requirement(analysis: dict) -> str:
    rows = analysis.get("requirements", [])
    matched = [item for item in rows if int(item.get("score", 0)) >= 3]
    if matched:
        return str(matched[0].get("requirement", "None identified"))
    return "None identified"


def weakest_requirement(analysis: dict) -> str:
    rows = analysis.get("requirements", [])
    if not rows:
        return "None identified"
    if all(requirement_status(item) == "matched" for item in rows):
        return "No weak requirement identified"
    ordered = sorted(rows, key=lambda item: int(item.get("score", 0)))
    return str(ordered[0].get("requirement", "None identified"))


def missing_criteria_count(analysis: dict) -> int:
    return sum(1 for item in analysis.get("requirements", []) if requirement_status(item) == "missing")


def recruiter_next_step(analysis: dict) -> str:
    category = fit_category(analysis)
    if category == "Strong evidence":
        return "Review evidence notes and prepare focused follow-up questions."
    if category == "Partial evidence":
        return "Verify weaker criteria before moving the review forward."
    return "Clarify must-have evidence before giving this CV review priority."


def requirements_dataframe(analysis: dict) -> pd.DataFrame:
    rows = []
    for item in analysis.get("requirements", []):
        requirement = str(item.get("requirement", ""))
        rows.append(
            {
                "Requirement": requirement,
                "Type": item.get("importance", ""),
                "Status": requirement_status(item),
                "Evidence found in CV": item.get("cv_evidence", ""),
                "Confidence": item.get("confidence", ""),
                "Recruiter note": st.session_state.recruiter_notes.get(requirement, ""),
            }
        )
    return pd.DataFrame(rows)


def render_hero() -> None:
    st.markdown(
        """
        <section class="hero">
            <h1>AI Recruitment Screening Assistant</h1>
            <h2>A portfolio prototype for structured, evidence-based CV screening.</h2>
            <p>
                This tool helps recruiters compare a CV against role requirements using transparent scoring,
                evidence highlights and interview follow-up questions. It supports human review rather than
                replacing hiring judgement.
            </p>
            <div class="badge-row">
                <span class="badge">Prototype Mode</span>
                <span class="badge">Local Logic</span>
                <span class="badge">Human Review</span>
                <span class="badge">AI-ready</span>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_workflow() -> None:
    steps = [
        ("Step 1", "Select role template"),
        ("Step 2", "Review criteria"),
        ("Step 3", "Load demo CV"),
        ("Action", "Run screening"),
        ("Step 4", "Review screening result"),
        ("Step 5", "Save or export report"),
    ]
    html = "".join(f'<div class="step"><span>{label}</span><strong>{text}</strong></div>' for label, text in steps)
    st.markdown(f'<div class="workflow">{html}</div>', unsafe_allow_html=True)


def render_criteria_editor(selected_role: str) -> tuple[list[str], list[str]]:
    st.markdown("#### Step 2: Review editable criteria")
    with st.expander("Edit criteria", expanded=True):
        st.caption("Recruiter control: edit the must-have and nice-to-have criteria before running the screening support workflow.")
        must_text = st.text_area(
            "Must-have requirements",
            value="\n".join(st.session_state.must_have_skills),
            height=170,
            key=f"must_text_{selected_role}",
        )
        nice_text = st.text_area(
            "Nice-to-have requirements",
            value="\n".join(st.session_state.nice_to_have_skills),
            height=150,
            key=f"nice_text_{selected_role}",
        )
        must_have = split_requirements(must_text)
        nice_to_have = split_requirements(nice_text)
        st.session_state.must_have_skills = must_have
        st.session_state.nice_to_have_skills = nice_to_have
        return must_have, nice_to_have


def render_input_panel() -> tuple[str, str, str]:
    st.markdown("### Main Workflow")
    col_role, col_cv = st.columns([0.9, 1.1])

    with col_role:
        st.markdown("#### Step 1: Select role template")
        role_select_col, _ = st.columns([0.58, 0.42])
        with role_select_col:
            selected_role = st.selectbox("Role template", list(DEMO_JOB_SETS), key="role_template")
        sync_role_criteria(selected_role)
        must_have, nice_to_have = render_criteria_editor(selected_role)

    with col_cv:
        st.markdown("#### Step 3: Load demo CV")
        cv_names = [item["name"] for item in DEMO_CVS]
        cv_select_col, _ = st.columns([0.5, 0.5])
        with cv_select_col:
            selected_demo_name = st.selectbox("Candidate", cv_names, key="demo_cv_name")
        selected_cv = demo_cv_lookup()[selected_demo_name]

        st.markdown(
            f"""
            <p class="small-muted">
                This prototype uses built-in demo CVs only, keeping the workflow local, repeatable and easy to review.
            </p>
            <div class="panel">
                <strong>{escape(selected_cv['name'])}</strong><br>
                <span class="small-muted">Demo tag: {escape(selected_cv['tag'])} | Target role: {escape(selected_cv['target'])}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        candidate_name = selected_cv["name"]
        cv_text = selected_cv["text"]

        if st.button("Run Screening", type="primary", use_container_width=True):
            with st.spinner("Checking local evidence against the selected criteria..."):
                analysis = score_cv(
                    candidate_name=candidate_name,
                    cv_text=cv_text,
                    role_name=selected_role,
                    must_have=must_have,
                    nice_to_have=nice_to_have,
                    darkhorse_mode=False,
                )
                validate_analysis_payload(analysis)
                st.session_state.current_analysis = analysis
                st.session_state.current_cv_source = selected_cv["name"]
                st.session_state.recruiter_notes = {}

    return selected_role, selected_demo_name, st.session_state.current_cv_source


def render_snapshot(analysis: dict) -> None:
    st.markdown("## 1. Overall Match Snapshot")
    st.markdown(
        """
        <div class="callout">
            This tool does not make hiring decisions. It supports recruiter review by showing structured evidence,
            gaps and follow-up questions.
        </div>
        """,
        unsafe_allow_html=True,
    )

    cards = [
        ("Match score", f"{analysis['overall_match_score']}/100", "score-card"),
        ("Fit category", fit_category(analysis), ""),
        ("Strongest matched requirement", strongest_requirement(analysis), ""),
        ("Weakest requirement", weakest_requirement(analysis), ""),
        ("Missing criteria", str(missing_criteria_count(analysis)), ""),
        ("Recruiter next step", recruiter_next_step(analysis), ""),
    ]
    html = ""
    for label, value, class_name in cards:
        html += f'<div class="metric-card {class_name}"><span>{escape(label)}</span><strong>{escape(value)}</strong></div>'
    st.markdown(f'<div class="snapshot">{html}</div>', unsafe_allow_html=True)


def render_evidence_table(analysis: dict) -> pd.DataFrame:
    st.markdown("## 2. Requirement Evidence Table")
    table = requirements_dataframe(analysis)
    edited = st.data_editor(
        table,
        use_container_width=True,
        hide_index=True,
        disabled=["Requirement", "Type", "Status", "Evidence found in CV", "Confidence"],
        column_config={
            "Recruiter note": st.column_config.TextColumn(
                "Recruiter note",
                help="Add human review notes, follow-up context or verification comments.",
            )
        },
    )
    st.session_state.recruiter_notes = {
        row["Requirement"]: row.get("Recruiter note", "") for row in edited.to_dict("records")
    }
    return edited


def render_list_section(title: str, items: list[str]) -> None:
    st.markdown(f"## {title}")
    if not items:
        st.caption("None identified from the supplied CV text.")
        return
    for item in items:
        st.markdown(f"- {item}")


def render_questions(analysis: dict) -> None:
    st.markdown("## 5. Interview Questions")
    questions = analysis.get("suggested_interview_questions", [])
    if not questions:
        st.caption("No follow-up questions generated.")
        return
    for item in questions:
        st.markdown(f"**{item.get('question', '')}**")
        st.caption(item.get("reason", "Use this to verify evidence depth."))


def render_save_export(analysis: dict, evidence_table: pd.DataFrame) -> None:
    st.markdown("## 6. Save / Export Report")
    save_col, export_col, _ = st.columns([0.18, 0.12, 0.7], gap="small")
    report = analysis_to_markdown(analysis)
    filename_base = analysis["candidate_name"].replace(" ", "_").lower()

    with save_col:
        if st.button("Save Candidate", type="primary"):
            saved = st.session_state.saved_results
            saved = [item for item in saved if item["candidate_name"] != analysis["candidate_name"]]
            saved.append(dict(analysis))
            st.session_state.saved_results = saved
            st.session_state.save_candidate_notice = True
    with export_col:
        with st.popover("Export"):
            st.download_button(
                "Export JSON",
                data=json.dumps(analysis, indent=2),
                file_name=f"{filename_base}_analysis.json",
                mime="application/json",
            )
            st.download_button(
                "Export CSV",
                data=evidence_table.to_csv(index=False),
                file_name=f"{filename_base}_requirements.csv",
                mime="text/csv",
            )
            st.download_button(
                "Export Markdown",
                data=report,
                file_name=f"{filename_base}_report.md",
                mime="text/markdown",
            )

    if st.session_state.save_candidate_notice:
        st.success("Candidate review saved for comparison.")


def render_results() -> None:
    analysis = st.session_state.current_analysis
    if not analysis:
        st.info("Run screening to review evidence, gaps, risk flags, interview questions and exports.")
        return

    st.markdown("### Step 4: Review Screening Result")
    render_snapshot(analysis)
    evidence_table = render_evidence_table(analysis)
    render_list_section("3. Missing or Weak Areas", analysis.get("missing_or_weak_skills", []))
    render_list_section("4. Risk Flags", analysis.get("risk_flags", []))
    render_questions(analysis)
    render_save_export(analysis, evidence_table)


def comparison_summary(item: dict) -> dict:
    return {
        "Name": item.get("candidate_name", ""),
        "Selected role": item.get("role_name", ""),
        "Match score": f"{item.get('overall_match_score', 0)}/100",
        "Strongest area": strongest_requirement(item),
        "Weakest area": weakest_requirement(item),
        "Missing criteria count": missing_criteria_count(item),
        "Risk flags count": len(item.get("risk_flags", [])),
    }


def render_saved_and_compare() -> None:
    st.markdown("### Saved Candidates")
    saved = st.session_state.saved_results
    if not saved:
        st.caption("Saved candidate reviews will appear here after screening.")
        return

    for item in saved:
        st.markdown(
            f"""
            <div class="saved-card">
                <strong>{escape(item['candidate_name'])}</strong>
                <small>{escape(item.get('role_name', ''))} | {item['overall_match_score']}/100 | {fit_category(item)}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Compare Evidence")
    st.caption("Review differences side by side. The app does not rank candidates as best or worst.")
    if len(saved) < 2:
        st.caption("Save at least two candidate reviews to compare evidence.")
        return

    names = [item["candidate_name"] for item in saved]
    left_col, right_col = st.columns(2)
    with left_col:
        left_name = st.selectbox("Candidate A", names, key="compare_a")
    with right_col:
        right_index = 1 if len(names) > 1 else 0
        right_name = st.selectbox("Candidate B", names, index=right_index, key="compare_b")

    selected = [next(item for item in saved if item["candidate_name"] == name) for name in [left_name, right_name]]
    st.dataframe(pd.DataFrame([comparison_summary(item) for item in selected]), use_container_width=True, hide_index=True)


def render_ai_concept_layer() -> None:
    st.markdown("## What Live AI Would Add")
    st.markdown(
        """
        The current version uses local rule-based logic: role templates, editable criteria, keyword matching,
        evidence extraction and template-based feedback. A future API integration could improve the workflow
        without changing the human review principle.
        """
    )
    cards = [
        ("Prototype mode", "Works now without an API key and avoids claiming live AI where none is used."),
        ("Local rule-based logic", "Uses transparent keyword matching, structured criteria and repeatable scoring."),
        ("AI-ready workflow", "The interface already separates inputs, evidence review, gaps, risks and reporting."),
        ("Future API integration", "Could add richer CV parsing, nuanced skill matching, clearer reasoning summaries, stronger questions, natural-language reports and consistency checks across candidates."),
    ]
    html = "".join(
        f'<div class="concept-card"><h4>{escape(title)}</h4><p>{escape(copy)}</p></div>'
        for title, copy in cards
    )
    st.markdown(f'<div class="concept-grid">{html}</div>', unsafe_allow_html=True)


def render_case_study() -> None:
    st.markdown("## Case Study")
    sections = [
        (
            "Original idea",
            "The original idea was to create an AI recruitment screening assistant that helps recruiters review CVs against role requirements in a more structured way.",
        ),
        (
            "Why no API in this version",
            "This portfolio version does not use an external AI API. Instead of pretending to use live AI, it uses local rule-based logic to demonstrate the workflow clearly and honestly.",
        ),
        (
            "Functional workaround",
            "The prototype uses role templates, editable criteria, keyword matching, evidence extraction and scoring rules. This allows the app to produce useful screening feedback without needing an API key.",
        ),
        (
            "Three-layer prototype approach",
            "The project is designed across three layers. The functional demo layer shows what works now. The AI concept layer explains what live AI would improve. The human review layer makes clear that the tool supports recruiter judgement rather than replacing it.",
        ),
        (
            "Human review principle",
            "The app does not make hiring decisions. It shows evidence, gaps, risks and follow-up questions so a recruiter can review candidates more consistently and transparently.",
        ),
        (
            "Future AI integration",
            "A future version could connect to an AI API to improve CV parsing, evidence extraction, skill matching, reasoning summaries and report writing.",
        ),
        (
            "What this demonstrates",
            "This project shows practical AI workflow design, product thinking, structured analysis, UX design, responsible AI awareness and basic JavaScript logic.",
        ),
    ]
    html = "".join(
        f'<div class="case-card"><h4>{escape(title)}</h4><p>{escape(copy)}</p></div>'
        for title, copy in sections
    )
    st.markdown(f'<div class="case-grid">{html}</div>', unsafe_allow_html=True)


def render_qa() -> None:
    with st.expander("Responsible use notes", expanded=False):
        st.write("This app supports evidence-based screening, recruiter control, editable criteria, transparent scoring, human judgement and auditable review.")
        st.write("It should not be used for automated hiring or to infer protected characteristics.")
        st.write("Use the outputs as screening support: review priority, evidence strength, areas to verify, recruiter notes and follow-up questions.")


def main() -> None:
    ensure_state()
    apply_page_styles()
    render_hero()
    render_workflow()
    render_input_panel()
    render_results()
    st.divider()
    render_saved_and_compare()
    st.divider()
    render_ai_concept_layer()
    st.divider()
    render_case_study()
    render_qa()


if __name__ == "__main__":
    main()
