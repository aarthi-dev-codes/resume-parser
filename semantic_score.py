
import os
import json
import numpy as np
from sentence_transformers import SentenceTransformer


# 1. FILE PATHS

FOLDER_PATH = r"C:\Users\AarthiAzhakesan\Documents\multiple resume(json)"

RESUME_JSON = os.path.join(
    FOLDER_PATH,
    "organized_resumes.json"
)

JOB_DESCRIPTION_FILE = os.path.join(
    FOLDER_PATH,
    "job_description.txt"
)

OUTPUT_FILE = os.path.join(
    FOLDER_PATH,
    "resume_match_scores.json"
)


# 2. MODEL SETTINGS

MODEL_NAME = "all-MiniLM-L6-v2"

MATCHING_SECTIONS = [
    "Summary",
    "Skills",
    "Experience",
    "Projects",
    "Education",
    "Certifications",
    "Achievements"
]


# 3. LOAD JOB DESCRIPTION

def load_job_description():

    if not os.path.exists(JOB_DESCRIPTION_FILE):

        print("Job description file not found!")
        return ""

    with open(
        JOB_DESCRIPTION_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read().strip()


# 4. BUILD RESUME TEXT

def build_resume_text(resume):

    sections = resume.get("sections", {})

    parts = []

    for section_name in MATCHING_SECTIONS:

        section_text = sections.get(
            section_name,
            ""
        )

        if section_text:
            parts.append(section_text)

    return "\n".join(parts).strip()


# 5. CALCULATE SEMANTIC SIMILARITY

def calculate_similarity(
    model,
    job_description,
    resume_text
):

    embeddings = model.encode(
        [
            job_description,
            resume_text
        ],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    similarity = float(
        np.dot(
            embeddings[0],
            embeddings[1]
        )
    )

    return similarity * 100


# 6. MAIN PROGRAM

def main():
    
# API RANKING FUNCTION

def rank_resumes(resumes, job_description, model):

    results = []

    for resume in resumes:

        resume_text = build_resume_text(resume)

        if not resume_text:
            continue

        score = calculate_similarity(
            model,
            job_description,
            resume_text
        )

        results.append({
            "name": resume.get("name", "Unknown"),
            "file": resume.get("file", ""),
            "semantic_similarity_score": round(score, 2)
        })

    results.sort(
        key=lambda item: item["semantic_similarity_score"],
        reverse=True
    )

    for rank, result in enumerate(results, start=1):
        result["rank"] = rank

    return results


    if not os.path.exists(RESUME_JSON):

        print("Resume JSON file not found!")
        print("Run extract_MR.py first.")
        return

    with open(
        RESUME_JSON,
        "r",
        encoding="utf-8"
    ) as file:

        resumes = json.load(file)

    job_description = load_job_description()

    if not job_description:

        print("Job description is empty!")
        return

    if not resumes:

        print("No resumes available.")
        return

    print("Loading semantic similarity model...")
    print("First run may take a few minutes.")

    model = SentenceTransformer(MODEL_NAME)

    results = []

    for resume in resumes:

        resume_text = build_resume_text(resume)

        if not resume_text:

            print(
                "Skipping resume:",
                resume.get("file", "Unknown")
            )

            continue

        score = calculate_similarity(
            model,
            job_description,
            resume_text
        )

        results.append({

            "name": resume.get("name", "Unknown"),

            "file": resume.get("file", ""),

            "semantic_similarity_score": round(
                score,
                2
            )

        })

    results.sort(
        key=lambda item: item[
            "semantic_similarity_score"
        ],
        reverse=True
    )

    for rank, result in enumerate(
        results,
        start=1
    ):

        result["rank"] = rank

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n--- RESUME MATCHING RESULTS ---")

    for result in results:

        print(
            str(result["rank"]) +
            ". " +
            result["name"] +
            " - " +
            str(
                result["semantic_similarity_score"]
            ) +
            "%"
        )

    print("\nScores saved at:")
    print(OUTPUT_FILE)

    print(
        "\nNote: Similarity score is not "
        "a probability or final hiring decision."
    )


# 7. PROGRAM START

if __name__ == "__main__":

    main()
