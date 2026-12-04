
import streamlit as st
import requests
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Parser",
    page_icon="📄",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/upload-resumes"

# ---------------- HEADER ----------------

st.title("📄 AI-Powered Resume Parser")
st.write(
    "Upload multiple PDF resumes and rank candidates "
    "based on a Job Description."
)

st.divider()

# ---------------- RESUME UPLOAD ----------------

st.subheader("1. Upload Resumes")

uploaded_files = st.file_uploader(
    "Choose PDF resume files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"{len(uploaded_files)} resume(s) selected.")

# ---------------- JOB DESCRIPTION ----------------

st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Job Description",
    height=200,
    placeholder="Enter job title, required skills and qualifications..."
)

# ---------------- RANK CANDIDATES ----------------

if st.button("Rank Candidates", type="primary"):

    if not uploaded_files:
        st.warning("Please upload at least one PDF resume.")

    elif not job_description.strip():
        st.warning("Please enter a Job Description.")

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
                "Processing resumes and ranking candidates..."
            ):

                response = requests.post(
                    API_URL,
                    files=files,
                    data=data,
                    timeout=300
                )

            # ---------------- API RESPONSE ----------------

            if response.status_code == 200:

                result = response.json()

                st.success(
                    "Resume ranking completed successfully!"
                )

                candidates = result.get(
                    "ranked_candidates", []
                )

                total_files = result.get("total_files", 0)

                # ---------------- DASHBOARD ----------------

                st.divider()
                st.header("📊 Candidate Ranking Dashboard")

                if candidates:

                    top_score = float(
                        candidates[0].get(
                            "semantic_similarity_score", 0
                        )
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric(
                            "Total Candidates",
                            total_files
                        )

                    with col2:
                        st.metric(
                            "Top Match Score",
                            f"{top_score:.2f}%"
                        )

                    st.divider()

                    # ---------------- CANDIDATE CARDS ----------------

                    st.subheader("Ranked Candidates")

                    for index, candidate in enumerate(
                        candidates, start=1
                    ):

                        name = candidate.get(
                            "name", "Unknown"
                        )

                        score = float(
                            candidate.get(
                                "semantic_similarity_score", 0
                            )
                        )

                        rank = candidate.get("rank", index)

                        filename = candidate.get(
                            "file", "Unknown file"
                        )

                        with st.container(border=True):

                            col1, col2 = st.columns([3, 1])

                            with col1:
                                st.subheader(
                                    f"#{rank} - {name}"
                                )
                                st.caption(filename)

                            with col2:
                                st.metric(
                                    "Similarity Score",
                                    f"{score:.2f}%"
                                )

                            st.progress(
                                min(max(score / 100, 0.0), 1.0)
                            )

                    # ---------------- CSV DOWNLOAD ----------------

                    st.divider()
                    st.subheader("Download Results")

                    results_df = pd.DataFrame(candidates)

                    csv_data = results_df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="Download Ranked Results (CSV)",
                        data=csv_data,
                        file_name="resume_ranking_results.csv",
                        mime="text/csv"
                    )

                else:
                    st.warning(
                        "No candidates were returned by the API."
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
