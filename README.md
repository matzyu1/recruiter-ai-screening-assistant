# Recruiter AI Screening Assistant

Recruiter AI Screening Assistant is a portfolio-ready prototype for structured, evidence-based CV screening support. It helps a recruiter compare a demo candidate CV against role requirements, review evidence and gaps, save candidate reviews, compare saved candidates, and export reports.

The published GitHub Pages version is a static site. It uses local JavaScript logic only and does not call an external AI API.

## Visual Guide

![Recruiter AI Screening Assistant walkthrough](./assets/CV_Screening_Assistant.gif)

<p>
  <a href="https://screening.matt-yu.com/" target="_blank" rel="noopener noreferrer"><strong>Check out my work here!</strong></a>
</p>

## Problem

Recruiters and hiring managers often need to review CVs quickly while keeping screening consistent, auditable, and fair. Manual screening can be time-consuming, and unstructured chatbot answers can be hard to inspect or challenge.

This project demonstrates a more transparent workflow: criteria are visible, scoring is rule-based, evidence is shown, and human judgement stays in control.

## Key Features

- Static GitHub Pages demo with no backend required
- Junior role templates for:
  - Junior Accountant
  - Junior Marketing Analyst
  - Junior Operations Coordinator
- Editable must-have and nice-to-have criteria
- Built-in demo CVs
- Local keyword matching and scoring
- Evidence table for each requirement
- Missing or weak areas
- Risk flags where evidence is missing or unclear
- Suggested interview follow-up questions
- Save Candidate workflow
- Candidate comparison view
- Export options for JSON, CSV, and Markdown
- Case study section explaining the three-layer prototype approach
- Responsible AI wording that makes clear the tool supports human review only

## How It Works

1. Select a role template.
2. Review or edit must-have and nice-to-have criteria.
3. Select a built-in demo CV.
4. Run screening.
5. Review the match snapshot, evidence table, gaps, risk flags, and follow-up questions.
6. Save the candidate review or export a report.

The scoring is intentionally transparent. It uses local rule-based logic, keyword aliases, and template-based feedback. This keeps the demo honest: it shows the intended AI workflow without pretending to use live AI.

## Tech Stack

Published static demo:

- HTML
- CSS
- Vanilla JavaScript
- GitHub Pages

Source prototype and tests:

- Python
- Streamlit
- pandas
- pypdf
- docx2txt
- pytest

## Live Demo

[https://screening.matt-yu.com/](https://screening.matt-yu.com/)

## Portfolio Case Study Note

This project is designed as a portfolio case study for AI workflow design. It demonstrates:

- practical AI product thinking
- responsible AI boundaries
- transparent scoring and evidence review
- recruiter-friendly UX
- local-first prototyping without an API key
- a clear path for future AI API integration

The app does not make hiring decisions. It supports recruiter review by showing structured evidence, gaps, risks, and follow-up questions.

## Run The Static Site Locally

Open `index.html` directly in a browser, or serve the folder with a simple local server:

```bash
python -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

## Optional Streamlit Prototype

The repository also keeps the Streamlit source version for local experimentation and Python test coverage.

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Run tests:

```bash
pytest
```

No API key, backend, database, or private environment variables are required for either the static demo or the local rule-based prototype.
