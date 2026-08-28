import streamlit as st

def render_candidate_details(all_results):
    """Renders the detailed analysis results for each candidate.

    Args:
        all_results (list): A list of dictionaries, each containing analysis results for a resume.
    """
    st.subheader("Detailed Analysis Results")
    for res in all_results:
        expander_title = f"{res['filename']} | {res['match_score']}%"
        with st.expander(expander_title):
            col1, col2 = st.columns(2)
            with col1:
                st.metric(
                    label="Match Score",
                    value=f"{res['match_score']}%"
                )

            with col2:
                st.write(
                    f"**Recommendation:** {res['recommendation']}"
                )

            st.write("### Strengths")
            if res['strengths']:
                for strength in res['strengths']:
                    st.write(f"• {strength}")
            else:
                st.write("No strengths identified.")

            st.write("### Gaps")
            if res['gaps']:
                for gap in res['gaps']:
                    st.write(f"• {gap}")
            else:
                st.write("No gaps identified.")

            st.write("### Summary")
            summary_text = res.get('summary', 'No summary available.')
            st.info(summary_text)
