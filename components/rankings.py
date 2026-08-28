import streamlit as st
import pandas as pd


def build_ranking_data(results):
    ranking_data = []
    for rank, res in enumerate(results, start=1):
        ranking_data.append({
            "Rank": rank,
            "Filename": res.get("filename", "N/A"),
            "Match Score": f"{res.get('match_score', 0)}%",
            "Recommendation": res.get("recommendation", "N/A"),
        })
    return ranking_data


def render_rankings(all_results):
    """
    Args:
        all_results (list): A list of dictionaries, each containing analysis results for a resume.
    """
    if not all_results:
        st.info("No candidates available to display.")
        return

    # Sort all candidates by match score in descending order
    sorted_results = sorted(
        all_results,
        key=lambda res: res.get("match_score", 0),
        reverse=True,
    )

    # 1. Top 5 Recommended Candidates
    st.subheader("Top Recommended Candidates")
    top_df = pd.DataFrame(build_ranking_data(sorted_results[:5]))
    st.dataframe(top_df, use_container_width=True)

    # 2. All Candidates
    st.subheader("All Candidates")
    ranked_df = pd.DataFrame(build_ranking_data(sorted_results))
    st.dataframe(ranked_df, use_container_width=True)

    # 3. CSV Export Button
    csv_data = ranked_df.to_csv(index=False)
    st.download_button(
        label="Download Rankings as CSV",
        data=csv_data,
        file_name="candidate_rankings.csv",
        mime="text/csv",
    )