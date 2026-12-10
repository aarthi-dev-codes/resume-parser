# AI-Powered Resume Parser and Candidate Ranking System

An AI-powered Resume Parser and Candidate Ranking System that extracts information from multiple PDF resumes and ranks candidates based on their semantic similarity to a given job description.

## Project Overview

This project helps simplify the initial resume screening process by automating resume information extraction and candidate ranking.

Users can upload multiple PDF resumes and enter a job description. The system extracts resume information, processes the text, calculates semantic similarity scores, and ranks candidates based on their relevance to the job description.

## Features

- Upload multiple PDF resumes.
- Extract text from PDF resumes.
- Organize extracted resume information into sections.
- Accept job descriptions as input.
- Generate semantic embeddings using Sentence Transformers.
- Calculate semantic similarity between resumes and job descriptions.
- Rank candidates based on similarity scores.
- Display candidate rankings through a Streamlit dashboard.
- Download candidate ranking results as a CSV file.
- Validate empty inputs and invalid file uploads.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | Extracts text from PDF resumes |
| Pandas | Data handling and organization |
| NLP | Text processing |
| Sentence Transformers | Generates semantic embeddings |
| all-MiniLM-L6-v2 | Pretrained model for semantic embeddings |
| NumPy | Similarity calculations |
| FastAPI | Backend API development |
| Uvicorn | Runs the FastAPI application |
| Streamlit | Frontend dashboard |
| Requests | Frontend and backend API communication |

## Project Structure

```text
Resume-Parser/
│
├── .gitignore
├── README.md
├── requirements.txt
├── frontend.py
├── main_multiple.py
├── extract_mr.py
├── semantic_score.py
└── AI-Powered Resume Parser and Candidate Ranking System.pdf
```

## How It Works

1. The user uploads multiple PDF resumes through the Streamlit frontend.
2. The frontend sends the resumes and job description to the FastAPI backend.
3. The backend validates the inputs and processes the uploaded resumes.
4. PyMuPDF extracts text from the PDF resumes.
5. The extracted information is organized and processed.
6. Sentence Transformers generates semantic embeddings for the resumes and job description.
7. NumPy is used to calculate cosine similarity scores.
8. Candidates are ranked according to their similarity scores.
9. The results are displayed in the Streamlit dashboard.
10. Users can download the ranking results as a CSV file.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aarthi-dev-codes/resume-parser.git
```

### 2. Navigate to the Project Folder

```bash
cd resume-parser
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

```bash
uvicorn main_multiple:app --reload
```

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### 5. Start the Streamlit Frontend

Open another terminal in the project folder and run:

```bash
streamlit run frontend.py
```

Frontend URL: http://localhost:8501

## Example Usage

1. Open the Resume Parser dashboard.
2. Upload one or more PDF resumes.
3. Enter a job description.
4. Click the Rank Candidates button.
5. View the ranked candidates and their similarity scores.
6. Download the results as a CSV file.

## Important Note

The similarity score represents how closely a resume matches the given job description based on semantic similarity. It is not a hiring probability or a guarantee of candidate suitability.

The current version supports text-based PDF resumes. Scanned image-only PDF resumes are not supported yet.

## Future Enhancements

- Matched and missing skill identification.
- Candidate comparison and filtering.
- Improved resume information extraction.
- Database integration.
- Deployment as a web application.

## Project Objective

To develop a practical resume screening application that combines Natural Language Processing, semantic similarity, and API integration to help organize and rank multiple resumes against job descriptions.

---

**GitHub Repository:** https://github.com/aarthi-dev-codes/resume-parser
