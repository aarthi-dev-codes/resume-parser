# Resume Parser & Candidate Ranking System

An AI-powered Resume Parser and Candidate Ranking System that extracts information from multiple PDF resumes and ranks candidates based on their similarity to a given job description.

## Project Overview

This project helps simplify the initial resume screening process.

Users can upload multiple PDF resumes and enter a job description. The system extracts resume information, processes the content, calculates semantic similarity scores, and ranks candidates based on their relevance to the job description.

## Features

- Upload multiple PDF resumes.
- Extract text from PDF resumes.
- Organize extracted resume information.
- Accept job descriptions as input.
- Calculate semantic similarity using Sentence Transformers.
- Rank candidates based on similarity scores.
- Display candidate rankings through a Streamlit dashboard.
- Download candidate ranking results as a CSV file.
- Validate empty inputs and invalid file uploads.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction |
| Pandas | Data handling |
| NLP | Text processing |
| Sentence Transformers | Semantic embeddings |
| NumPy | Similarity calculations |
| FastAPI | Backend API |
| Streamlit | Frontend dashboard |
| Requests | Frontend and API communication |

## Project Structure
Resume-Parser/
│
├── README.md
├── requirements.txt
│
└── back_up/
    ├── frontend.py
    ├── main_multiple.py
    ├── extract_mr.py
    ├── semantic_score.py
    ├── sample resumes
    └── project data files
## How It Works

1. The user uploads multiple PDF resumes through the frontend.
2. The frontend sends the resumes and job description to the FastAPI backend.
3. The backend extracts text from the uploaded resumes.
4. The extracted information is processed.
5. Sentence Transformers generates semantic embeddings.
6. Cosine similarity is used to compare resume content with the job description.
7. Candidates are ranked according to their similarity scores.
8. The results are displayed in the Streamlit dashboard.
9. Users can download the ranking results as a CSV file.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the backend and frontend folder

```bash
cd back_up
```

### 3. Install required packages
pip install -r requirements.txt

### 4. Start the FastAPI backend

Open a terminal inside the `back_up` folder:

```bash
uvicorn main_multiple:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 5. Start the Streamlit frontend

Open another terminal in the same `back_up` folder:

```bash
streamlit run frontend.py
```

The frontend will open in your browser, usually at:

`http://localhost:8501`

## Example Usage

1. Open the Resume Parser dashboard.
2. Upload one or more PDF resumes.
3. Enter a job description.
4. Click the ranking button.
5. View the ranked candidates and similarity scores.
6. Download the results as a CSV file.

## Important Note

The similarity score represents how closely a resume matches the given job description based on semantic similarity. It is not a hiring probability or a guarantee of candidate suitability.

## Future Enhancements

- Matched and missing skill identification.
- Candidate comparison and filtering.
- Improved resume information extraction.
- Database integration.
- Deployment as a web application.

## Project Objective

To develop a practical resume screening application that combines Natural Language Processing, semantic similarity, and API integration to help organize and rank multiple resumes against job descriptions.