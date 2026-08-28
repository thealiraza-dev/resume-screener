import streamlit as st
import os
from dotenv import load_dotenv
from utils.file_parser import extract_resume_text
from utils.gemini_analyzer import analyze_resume
from components.metrics import render_metrics
from components.hero import render_hero
from components.rankings import render_rankings
from components.candidate_details import render_candidate_details
from config.settings import USE_MOCK_DATA

# Load environment variables from .env file
load_dotenv()
MOCK_PROFILE_INDEX = 0


def get_mock_analysis():
    global MOCK_PROFILE_INDEX
    mock_profiles = [
        {
            "match_score": 85,
            "recommendation": "Strong candidate with relevant experience. Recommend for initial interview.",
            "strengths": ["Extensive experience in software development.", "Proficient in Python and Java.", "Good problem-solving skills."],
            "gaps": ["Limited experience with cloud platforms (AWS/GCP).", "No direct experience leading a team."],
            "summary": "This candidate demonstrates a strong background in software engineering with a solid grasp of core programming languages. While strong in individual contributions, there's an opportunity to develop cloud expertise and leadership skills."
        },
        {
            "match_score": 92,
            "recommendation": "Excellent fit for the role. Highly recommend for the next stage.",
            "strengths": ["Deep expertise in machine learning and data science.", "Proven track record of successful project delivery.", "Strong communication and presentation skills."],
            "gaps": ["Less experience in front-end development technologies."],
            "summary": "An outstanding candidate with specialized skills in ML and data science, perfectly aligning with the job description. Their project successes and communication abilities make them a prime candidate."
        },
        {
            "match_score": 70,
            "recommendation": "Potential candidate. Requires further evaluation on specific technical skills.",
            "strengths": ["Good understanding of software development lifecycle.", "Eager to learn and pick up new technologies quickly."],
            "gaps": ["Limited practical experience in a professional setting.", "Needs development in advanced algorithms."],
            "summary": "This candidate shows promise and a foundational understanding, but lacks extensive professional experience. A good fit for a junior role or a role with significant mentorship."
        },
        {
            "match_score": 60,
            "recommendation": "Entry-level candidate. Not a strong match for this senior position.",
            "strengths": ["Basic programming knowledge.", "Enthusiastic about technology."],
            "gaps": ["Lack of experience in relevant industry tools.", "Requires significant training."],
            "summary": "An entry-level candidate who would require substantial training to meet the requirements of this role. Better suited for an internship or very junior position."
        }
    ]
    
    mock_data = mock_profiles[MOCK_PROFILE_INDEX]
    MOCK_PROFILE_INDEX = (MOCK_PROFILE_INDEX + 1) % len(mock_profiles) # Cycle through profiles
    return mock_data

def load_css():
    with open("assets/styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

def main():
    """
    Main Streamlit application for the Resume Screening Tool.
    This file orchestrates the UI and integrates with utility functions.
    """
    st.set_page_config(page_title="Resume Screener", layout="wide")
    load_css()
    render_hero()

    # Initialize session state for UI flow
    if "results" not in st.session_state:
        st.session_state["results"] = None
    if "resume_texts" not in st.session_state:
        st.session_state["resume_texts"] = {}

    # State-based layout condition
    if st.session_state["results"] is None:
        # =====================================================================
        # 1. UPLOAD MODE
        # =====================================================================

        # Feature Cards
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("<div class='feature-card'>Multi Resume Upload</div>", unsafe_allow_html=True)
        with col2:
            st.markdown("<div class='feature-card'>AI Candidate Evaluation</div>", unsafe_allow_html=True)
        with col3:
            st.markdown("<div class='feature-card'>Automatic Ranking</div>", unsafe_allow_html=True)

        st.write("") # Add some space after the feature cards

        # Job description text area
        job_description = st.text_area(
            "Job Description", 
            placeholder="Enter the job description or role details here..."
        )

        # File uploader for resumes (PDF and DOCX supported)
        uploaded_files = st.file_uploader(
            "Upload Resumes (PDF, DOCX)", 
            type=["pdf", "docx"], 
            accept_multiple_files=True
        )

        if uploaded_files:
            # Extract and cache text in session state first so it is available for the analysis button
            for uploaded_file in uploaded_files:
                if uploaded_file.name not in st.session_state["resume_texts"]:
                    st.session_state["resume_texts"][uploaded_file.name] = extract_resume_text(uploaded_file)

            # Button to analyze the resumes appears immediately after file upload
            if st.button("Analyze Resume"):
                if not job_description.strip():
                    st.warning("Please enter a job description before analyzing.")
                elif not uploaded_files:
                    st.warning("Please upload at least one resume before analyzing.")
                else:
                    all_results = []
                    with st.spinner("Analyzing resumes..."):
                        for uploaded_file in uploaded_files:
                            resume_text = st.session_state["resume_texts"].get(uploaded_file.name, "")
                            if not resume_text:
                                st.warning(f"Could not extract text from {uploaded_file.name}.")
                                continue
                            if USE_MOCK_DATA:
                                result = get_mock_analysis()
                            else:
                                result = analyze_resume(job_description, resume_text)
                            all_results.append({
                                "filename": uploaded_file.name,
                                "match_score": result.get("match_score", "N/A"),
                                "recommendation": result.get("recommendation", "N/A"),
                                "strengths": result.get("strengths", []),
                                "gaps": result.get("gaps", []),
                                "summary": result.get("summary", "N/A")
                            })

                    # Convert match_score to int for sorting, handle 'N/A'
                    for res in all_results:
                        try:
                            res["match_score"] = int(res["match_score"])
                        except (ValueError, TypeError):
                            res["match_score"] = 0  # Default to 0 if N/A or invalid

                    # Sort results by match_score in descending order
                    all_results.sort(key=lambda x: x["match_score"], reverse=True)

                    # Add ranking order to each candidate
                    for i, res in enumerate(all_results):
                        res["ranking_order"] = i + 1

                    # Store results in session state and trigger rerun to switch to Results Mode
                    st.session_state["results"] = all_results
                    st.rerun()

    else:
        # =====================================================================
        # 2. RESULTS MODE
        # =====================================================================
        all_results = st.session_state["results"]

        # Back / reset button to return to Upload Mode
        if st.button("← Upload & Analyze New Resumes"):
            st.session_state["results"] = None
            st.session_state["resume_texts"] = {}
            st.rerun()

        st.subheader("Recruiter Dashboard")
        
        total_resumes = len(all_results)
        average_score = round(sum(res["match_score"] for res in all_results) / total_resumes) if total_resumes > 0 else 0
        strong_fits = sum(1 for res in all_results if res["match_score"] >= 90)
        consider_candidates = sum(1 for res in all_results if 70 <= res["match_score"] <= 89)

        render_metrics(total_resumes, average_score, strong_fits, consider_candidates)

        render_rankings(all_results)
        render_candidate_details(all_results)

if __name__ == "__main__":
    main()
