import streamlit as st

def render_metrics(total_resumes: int, average_score: int, strong_fits: int, consider_candidates: int) -> None:
    """Render the KPI / Metrics section.

    Args:
        total_resumes: Total number of resumes processed.
        average_score: Average match score (percentage).
        strong_fits: Count of candidates with score >= 90.
        consider_candidates: Count of candidates with score between 70 and 89.
    """
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-value">{total_resumes}</div>
                <div class="kpi-label">Total Resumes</div>
            </div>
        """, unsafe_allow_html=True)
    with metric_col2:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-value">{average_score}%</div>
                <div class="kpi-label">Average Score</div>
            </div>
        """, unsafe_allow_html=True)
    with metric_col3:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-value">{strong_fits}</div>
                <div class="kpi-label">Strong Fits (>=90%)</div>
            </div>
        """, unsafe_allow_html=True)
    with metric_col4:
        st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-value">{consider_candidates}</div>
                <div class="kpi-label">Consider Candidates (70-89%)</div>
            </div>
        """, unsafe_allow_html=True)
    st.write("---")  # Separator
