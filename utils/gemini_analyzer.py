"""
Utility for analyzing a resume using Google Gemini API.

The function analyze_resume sends the job description and resume text
to Gemini and returns a structured JSON-style dictionary.
"""

import os
import json
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini once
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    genai.configure(api_key=api_key)

_PROMPT_TEMPLATE = """
You are a senior Talent Acquisition Specialist.

Evaluate the resume against the job description.

Return ONLY valid JSON.

Example:

{{
  "match_score": 85,
  "recommendation": "Strong Fit",
  "strengths": [
    "Strong Python experience",
    "Relevant Streamlit experience"
  ],
  "gaps": [
    "Limited cloud deployment experience"
  ],
  "summary": "Candidate is a strong match for the role."
}}

Scoring guidance:
90-100 = Strong Fit
70-89 = Consider
0-69 = Weak Fit

Evaluate:
- Skills match
- Experience relevance
- Education relevance
- Project relevance
- Overall suitability

Job Description:
{job_description}

Resume Text:
{resume_text}
"""


def _extract_json(text: str) -> dict:
    """
    Extract JSON from Gemini response safely.
    """

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON found in Gemini response.")


def analyze_resume(job_description: str, resume_text: str) -> dict:
    """
    Analyze a resume against a job description using Gemini.
    """

    fallback = {
        "match_score": 0,
        "recommendation": "Weak Fit",
        "strengths": [],
        "gaps": [],
        "summary": "Analysis could not be performed."
    }

    try:
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = _PROMPT_TEMPLATE.format(
            job_description=job_description,
            resume_text=resume_text
        )

        response = model.generate_content(prompt)

        raw_response = response.text.strip()

        result = _extract_json(raw_response)

        required_keys = {
            "match_score",
            "recommendation",
            "strengths",
            "gaps",
            "summary"
        }

        if not required_keys.issubset(result.keys()):
            raise ValueError(
                f"Missing required fields. Received keys: {list(result.keys())}"
            )

        return result

    except Exception as e:
        print(f"Gemini Analysis Error: {e}")

        return fallback