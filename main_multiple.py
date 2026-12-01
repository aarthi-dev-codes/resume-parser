
import tempfile
import sys
from typing import List
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.openapi.utils import get_openapi

# Project folder path
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_FOLDER))

# Import project modules
import extract_mr
import semantic_score

# Create FastAPI application
app = FastAPI()

# Load semantic similarity model once
print("Loading semantic similarity model...")

model = semantic_score.SentenceTransformer(
    semantic_score.MODEL_NAME
)

print("Semantic model loaded successfully!")


@app.get("/")
def home():
    return {
        "message": "Resume Parser API is running"
    }


@app.post("/upload-resumes")
async def upload_resumes(
    resumes: List[UploadFile] = File(...),
    job_description: str = Form(...)
):
    if not job_description.strip():
            raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    extracted_resumes = []

    # Save uploaded PDFs temporarily
    with tempfile.TemporaryDirectory() as temp_folder:

              for index, resume in enumerate(resumes):

               filename = Path(resume.filename).name

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail=f"{filename} is not a PDF file."
        )

    file_path = Path(temp_folder) / f"{index}_{filename}"

    file_content = await resume.read()

    # Check whether uploaded file is empty
    if not file_content:
        raise HTTPException(
            status_code=400,
            detail=f"{filename} is empty."
        )
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_bytes(file_content)

    # Extract resume information
    extracted_data = extract_mr.process_resume(
        str(file_path)
    )

    extracted_resumes.append(extracted_data)
    # Calculate similarity and rank candidates
    ranked_results = semantic_score.rank_resumes(
        extracted_resumes,
        job_description,
        model
    )

    # Return API response
    return {
        "message": "Resume extraction and ranking completed successfully",
        "total_files": len(extracted_resumes),
        "job_description": job_description,
        "extracted_resumes": extracted_resumes,
        "ranked_candidates": ranked_results
    }


# Custom Swagger file upload display
def custom_openapi():

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Resume Parser API",
        version="1.0.0",
        routes=app.routes,
    )

    schema = openapi_schema["components"]["schemas"][
        "Body_upload_resumes_upload_resumes_post"
    ]

    schema["properties"]["resumes"]["items"]["format"] = "binary"

    app.openapi_schema = openapi_schema

    return app.openapi_schema


app.openapi = custom_openapi
