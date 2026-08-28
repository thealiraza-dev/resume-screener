import streamlit as st

def render_hero():
    """
    Renders the Hero Section of the Streamlit application.
    """
    st.markdown(
        """
        <div class="hero-section">
            <span class="badge">AI-Powered Recruitment</span>
            <h1>AI Resume Screening Assistant</h1>
            <p class="subtitle">Screen, rank and shortlist candidates using Gemini AI-powered recruiter analysis.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
