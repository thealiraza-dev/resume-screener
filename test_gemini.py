from utils.gemini_analyzer import analyze_resume

job_description = """
Looking for a Python developer with Streamlit experience.

Requirements:
- Python
- Streamlit
- API Integration
- AI/LLM Experience
"""

resume_text = """
Python Developer

Built Streamlit dashboards.
Worked with REST APIs.
Created AI-powered applications.
Integrated LLMs into business workflows.
"""

result = analyze_resume(
    job_description,
    resume_text
)

print("\nRESULT:")
print(result)