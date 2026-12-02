# Resume Parser and Job Description Matching System

A Python-based application that extracts information from multiple PDF resumes and ranks candidates based on their semantic similarity to a given Job Description (JD).

## Project Overview

The system helps compare multiple resumes against a job description. It extracts resume information, processes the content, and calculates semantic similarity scores to rank candidates.

## Features

- Extract text from PDF resumes using PyMuPDF.
- Identify candidate details such as name, email, and phone number.
- Organize extracted information into sections.
- Upload multiple PDF resumes through a FastAPI endpoint.
- Compare resumes with a given Job Description.
- Generate semantic similarity scores and candidate rankings.

## Technologies Used

- Python
- FastAPI
- PyMuPDF
- Sentence Transformers
- NumPy
- JSON

## Project Files

| File | Description |
|---|---|
| `extract_mr.py` | Extracts and organizes information from PDF resumes. |
| `semantic_score.py` | Calculates semantic similarity and ranks candidates. |
| `main_multiple.py` | Provides the FastAPI endpoint for uploading resumes and a Job Description. |
| `requirements.txt` | Lists the Python dependencies required for the project. |

## How It Works

1. Upload multiple PDF resumes.
2. Enter a Job Description.
3. Extract text and candidate information from the resumes.
4. Generate embeddings using a Sentence Transformer model.
5. Calculate semantic similarity scores.
6. Rank candidates based on their similarity scores.
7. Return the results as JSON through the API.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

Navigate to the folder containing `main_multiple.py` and run:

```bash
uvicorn main_multiple:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Use the `/upload-resumes` endpoint to upload PDF resumes and provide a Job Description.

## Note

The similarity score represents semantic similarity between a resume and a Job Description. It is not a guarantee of candidate suitability.

## Author

Developed as a Resume Parser and Job Description Matching project using Python.
