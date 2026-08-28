# AI Resume Screening Tool - Project Context

## Project Purpose

This project is an AI-powered recruiter assistant that helps recruiters:

* Upload multiple resumes
* Compare resumes against a job description
* Automatically rank candidates
* Generate shortlist recommendations
* Reduce manual resume screening effort

Primary goal:

Replace manual resume screening with AI-driven candidate shortlisting.

---

## Tech Stack

* Python 3.14
* Streamlit
* Google Gemini API
* PyPDF2
* python-docx
* pandas
* python-dotenv
* GitHub

---

## Architecture Rules

app.py:

* Main application orchestration
* Controls workflow and page flow
* Avoid placing business logic here

components/:

* UI rendering only
* Keep components modular

utils/:

* Business logic
* Resume parsing
* AI analysis
* Export functionality

config/:

* Runtime configuration
* Feature flags
* Environment handling

Do not duplicate business logic across files.

---

## Business Rules

The application is designed for recruiters.

Prioritize:

* Candidate shortlisting
* Fast review workflows
* Bulk resume processing
* Recruiter efficiency

Do not prioritize:

* Portfolio-style presentation
* Flashy visualizations
* Single-candidate winner workflows

---

## Candidate Ranking Rules

Candidates are ranked using:

```python
all_results.sort(
    key=lambda x: x["match_score"],
    reverse=True
)
```

Higher score must rank higher.

Ranking functionality is critical and should not be modified without approval.

---

## Gemini Integration Rules

Model:

* gemini-2.5-flash

Expected response schema:

```json
{
  "match_score": int,
  "recommendation": str,
  "strengths": list,
  "gaps": list,
  "summary": str
}
```

Do not change the schema without approval.

---

## Mock Mode Rules

Mock mode is a required feature.

Purpose:

* Development
* Testing
* Demos
* API quota protection

Current logic:

```python
USE_MOCK_DATA = (
    APP_MODE == "development"
    or not GEMINI_API_KEY
)
```

Do not remove mock mode.

---

## UI Philosophy

Dashboard > Report

Preferred workflow:

Upload Mode
↓
Results Mode

Recruiters should quickly:

* Upload resumes
* Analyze candidates
* Review rankings
* Review Top 3 candidates
* Export results

Avoid long report-style layouts.

---

## Coding Rules

* Preserve working functionality
* Prefer small incremental changes
* Avoid large refactors
* Do not rewrite stable code
* Make focused changes only
* Keep components modular
* Maintain separation of concerns

---

## Working Rules

Before making changes:

1. Read PROJECT_CONTEXT.md
2. Understand affected files
3. Preserve existing functionality
4. Modify only files required for the task
5. Avoid unrelated refactors
6. Explain changed files after implementation

---

## Things To Avoid

* Breaking ranking logic
* Removing mock mode
* Moving business logic into UI components
* Creating duplicate logic
* Large unrequested refactors
* Converting the app into a portfolio-style project

## Recruiter Workflow Rules

The application supports recruiter shortlisting workflows.

Important:

- Recruiters review multiple strong candidates.
- The application should prioritize candidate comparison.
- Avoid single-winner hiring workflows.
- Top candidate groups are preferred over a single highlighted winner.

## Change Management Rules

When implementing a task:

- Make the smallest possible change.
- Do not refactor unrelated files.
- Preserve existing functionality.
- If a task requires major restructuring, explain the impact before proceeding.
- Prefer incremental improvements over large rewrites.
