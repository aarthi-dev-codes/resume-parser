
import streamlit as st
import requests
import pandas as pd

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ResumeAI | Candidate Screening",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000/upload-resumes"


# ==================================================
# CUSTOM DESIGN / CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fc;
    color: #17243b;
}

[data-testid="stHeader"] {
    background-color: transparent;
}

[data-testid="stSidebar"] {
    background-color: #14233f;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #14233f, #24558b);
    padding: 32px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #dce8f8;
    font-size: 16px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #17243b;
    margin-top: 20px;
    margin-bottom: 12px;
}

.info-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e1e8f2;
    margin-bottom: 16px;
}

.candidate-name {
    font-size: 19px;
    font-weight: 700;
    color: #17243b;
}

.small-text {
    color: #718096;
    font-size: 13px;
}

div.stButton > button {
    background-color: #24558b;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #14233f;
    color: white;
}

div.stDownloadButton > button {
    background-color: #13856b;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

div.stDownloadButton > button:hover {
    background-color: #0c6954;
    color: white;
}

[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 13px;
    border: 1px solid #e1e8f2;
}

hr {
    border-color: #e1e8f2;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("# 📄 ResumeAI")
    st.caption("Smart Candidate Screening")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠  Dashboard")
    st.markdown("📂  Resume Screening")
    st.markdown("📊  Candidate Rankings")
    st.markdown("⬇️  Export Results")

    st.divider()

    st.markdown("### About")
    st.write(
        "An AI-powered application that "
        "extracts resume information and "
        "ranks candidates using semantic similarity."
    )

    st.divider()

    st.caption("Resume Parser Project | 2026")


# ==================================================
# MAIN HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <h1>📄 AI-Powered Resume Screening</h1>
    <p>
        Intelligent resume analysis and candidate ranking
        based on job description relevance.
    </p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# RESUME UPLOAD
# ==================================================

st.markdown(
    '<div class="section-title">01. Upload Candidate Resumes</div>',
    unsafe_allow_html=True
)

left, right = st.columns([2, 1])

with left:

    uploaded_files = st.file_uploader(
        "Choose PDF resume files",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can upload multiple PDF resumes."
    )

with right:

    st.markdown("""
    <div class="info-card">
        <h4>📁 Resume Upload</h4>
        <p class="small-text">
            Supported format: PDF<br>
            Multiple resume uploads supported.
        </p>
    </div>
    """, unsafe_allow_html=True)

if uploaded_files:

    st.success(
        f"✓ {len(uploaded_files)} resume(s) selected successfully."
    )


# ==================================================
# JOB DESCRIPTION
# ==================================================

st.markdown(
    '<div class="section-title">02. Job Description</div>',
    unsafe_allow_html=True
)

job_description = st.text_area(
    "Enter the job requirements",
    height=180,
    placeholder=(
        "Example: Python Developer with knowledge of "
        "Python, SQL, APIs, Pandas, NumPy and FastAPI..."
    ),
    help="Enter the job title, required skills and qualifications."
)


# ==================================================
# RANKING BUTTON
# ==================================================

st.markdown("")

rank_button = st.button(
    "🚀  Analyze Resumes & Rank Candidates",
    type="primary",
    use_container_width=True
)


# ==================================================
# PROCESS RESUMES THROUGH FASTAPI
# ==================================================

if rank_button:

    if not uploaded_files:

        st.warning("Please upload at least one PDF resume.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        files = [
            (
                "resumes",
                (file.name, file.getvalue(), "application/pdf")
            )
            for file in uploaded_files
        ]

        data = {
            "job_description": job_description
        }

        try:

            with st.spinner(
                "🤖 Analyzing resumes... Please wait."
            ):

                response = requests.post(
                    API_URL,
                    files=files,
                    data=data,
                    timeout=300
                )

            if response.status_code == 200:

                result = response.json()

                candidates = result.get(
                    "ranked_candidates", []
                )

                total_files = result.get("total_files", 0)

                if candidates:

                    st.session_state["ranked_candidates"] = candidates
                    st.session_state["total_files"] = total_files

                    st.success(
                        "Resume analysis completed successfully!"
                    )

                else:

                    st.warning(
                        "No candidates were returned by the API."
                    )

                    st.session_state.pop(
                        "ranked_candidates", None
                    )

            else:

                st.error(
                    f"API Error: {response.status_code}"
                )

                try:
                    st.json(response.json())
                except ValueError:
                    st.write(response.text)

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. "
                "Please check whether the backend is running."
            )

        except requests.exceptions.Timeout:

            st.error(
                "Request timed out. Please try again."
            )

        except requests.exceptions.RequestException as error:

            st.error(f"Request failed: {error}")


# ==================================================
# CANDIDATE RANKING DASHBOARD
# ==================================================

if "ranked_candidates" in st.session_state:

    candidates = st.session_state["ranked_candidates"]

    total_files = st.session_state["total_files"]

    st.divider()

    st.markdown(
        '<div class="section-title">03. Candidate Ranking Dashboard</div>',
        unsafe_allow_html=True
    )

    top_score = float(
        candidates[0].get(
            "semantic_similarity_score", 0
        )
    )

    # Dashboard metrics

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "👥 Total Candidates",
            total_files
        )

    with col2:

        st.metric(
            "🏆 Top Match Score",
            f"{top_score:.2f}%"
        )

    with col3:

        st.metric(
            "📄 Resumes Processed",
            len(candidates)
        )

    st.divider()

    st.markdown("### 🏅 Ranked Candidates")

    # Candidate cards

    for index, candidate in enumerate(
        candidates, start=1
    ):

        name = candidate.get("name", "Unknown")

        filename = candidate.get(
            "file", "Unknown file"
        )

        score = float(
            candidate.get(
                "semantic_similarity_score", 0
            )
        )

        rank = candidate.get("rank", index)

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:

                if rank == 1:
                    st.markdown(
                        f"### 🥇 #{rank} — {name}"
                    )

                elif rank == 2:
                    st.markdown(
                        f"### 🥈 #{rank} — {name}"
                    )

                elif rank == 3:
                    st.markdown(
                        f"### 🥉 #{rank} — {name}"
                    )

                else:
                    st.markdown(
                        f"### #{rank} — {name}"
                    )

                st.caption(f"📎 {filename}")

            with col2:

                st.metric(
                    "Similarity Score",
                    f"{score:.2f}%"
                )

            st.progress(
                min(max(score / 100, 0.0), 1.0)
            )

    # ==================================================
    # RESULTS TABLE
    # ==================================================

    st.divider()

    st.markdown("### 📊 Candidate Summary")

    results_df = pd.DataFrame([
        {
            "Rank": candidate.get("rank", index),
            "Candidate Name": candidate.get("name", "Unknown"),
            "Resume File": candidate.get("file", "Unknown"),
            "Similarity Score (%)": candidate.get(
                "semantic_similarity_score", 0
            )
        }
        for index, candidate in enumerate(
            candidates, start=1
        )
    ])

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )

    # ==================================================
    # CSV DOWNLOAD
    # ==================================================

    st.divider()

    st.markdown("### ⬇️ Export Candidate Results")

    csv_data = results_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Candidate Rankings (CSV)",
        data=csv_data,
        file_name="resume_ranking_results.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "Note: Similarity scores indicate semantic relevance "
        "to the job description. They are not hiring probabilities."
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#718096; padding:12px;">
        ResumeAI | AI-Powered Resume Parser & Candidate Ranking System
        <br>
        Built using Python, FastAPI, Streamlit and Sentence Transformers
    </div>
    """,
    unsafe_allow_html=True
)
