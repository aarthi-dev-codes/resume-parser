
import pymupdf
import os
import re
import json


# --------------------------------
# 1. FOLDER SETTINGS
# --------------------------------

FOLDER_PATH = r"C:\Users\AarthiAzhakesan\Documents\multiple resume(json)"

OUTPUT_FILE = os.path.join(
    FOLDER_PATH,
    "organized_resumes.json"
)


# --------------------------------
# 2. SECTION HEADING ALIASES
# --------------------------------

SECTION_ALIASES = {
    "Summary": [
        "summary",
        "professional summary",
        "profile summary",
        "career objective",
        "objective",
        "professional objective",
        "career profile",
        "profile",
        "about me",
        "personal profile"
    ],

    "Skills": [
        "skill",
        "skills",
        "technical skill",
        "technical skills",
        "key skills",
        "core skills",
        "core competencies",
        "core competencies and tools",
        "technical competencies",
        "areas of expertise",
        "technical expertise",
        "tools and technologies",
        "software skills",
        "programming languages",
        "technical tools",
        "technology stack",
        "technical proficiencies"
    ],

    "Education": [
        "education",
        "educational qualification",
        "educational qualifications",
        "academic qualification",
        "academic qualifications",
        "academic credentials",
        "academic background",
        "education details",
        "academics",
        "qualifications"
    ],

    "Experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "work history",
        "career history",
        "internship",
        "internships"
    ],

    "Projects": [
        "project",
        "projects",
        "academic projects",
        "personal projects",
        "technical projects",
        "project experience"
    ],

    "Certifications": [
        "certification",
        "certifications",
        "certificate",
        "certificates",
        "professional certifications",
        "courses",
        "training",
        "training and certifications",
        "courses and certifications"
    ],

    "Achievements": [
        "achievement",
        "achievements",
        "awards",
        "honors",
        "honours",
        "accomplishments",
        "recognition"
    ],

    "Personal Details": [
        "personal details",
        "personal information",
        "additional information",
        "contact details",
        "personal data"
    ],

    "Declaration": [
        "declaration",
        "self declaration"
    ],

    "Languages": [
        "language",
        "languages",
        "languages known",
        "known languages",
        "language skills",
        "spoken languages"
    ]
}


# Programming language classification aid

PROGRAMMING_LANGUAGE_NAMES = {
    "python", "java", "javascript", "typescript",
    "c", "c++", "c#", "sql", "r", "php",
    "ruby", "go", "golang", "swift", "kotlin",
    "scala", "perl", "dart", "rust", "objective-c",
    "matlab", "bash", "powershell"
}


# --------------------------------
# 3. TEXT CLEANING
# --------------------------------

def clean_text(text):

    text = str(text)

    text = text.replace("\u00a0", " ")
    text = text.replace("\uf0b7", " ")
    text = text.replace("•", " ")

    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()


def normalize(value):

    value = str(value).lower().strip()

    value = value.replace("&", " and ")
    value = value.replace("/", " ")
    value = value.replace("-", " ")

    value = re.sub(r"[^a-z0-9+# ]", " ", value)
    value = re.sub(r"\s+", " ", value)

    return value.strip()


# --------------------------------
# 4. HEADING DETECTION
# --------------------------------

def build_heading_map():

    heading_map = {}

    for section, headings in SECTION_ALIASES.items():

        for heading in headings:

            heading_map[normalize(heading)] = section

    return heading_map


HEADING_MAP = build_heading_map()


def detect_heading(line):

    normalized_line = normalize(line)

    if normalized_line in HEADING_MAP:

        return HEADING_MAP[normalized_line], ""

    for heading in sorted(
        HEADING_MAP,
        key=len,
        reverse=True
    ):

        pattern = (
            r"^" + re.escape(heading) +
            r"(?:\s*[:：–—-]\s*|\s+)(.*)$"
        )

        match = re.match(
            pattern,
            normalized_line,
            re.IGNORECASE
        )

        if match:

            original_pattern = (
                r"^\s*" +
                re.escape(heading).replace(r"\ ", r"\s+") +
                r"(?:\s*[:：–—-]\s*|\s+)(.*)$"
            )

            original_match = re.match(
                original_pattern,
                line,
                re.IGNORECASE
            )

            remaining = (
                original_match.group(1).strip()
                if original_match
                else match.group(1).strip()
            )

            return HEADING_MAP[heading], remaining

    if ":" in line:

        heading, remaining = line.split(":", 1)

        normalized_heading = normalize(heading)

        if normalized_heading in HEADING_MAP:

            return (
                HEADING_MAP[normalized_heading],
                remaining.strip()
            )

    return None, line

# --------------------------------
# 5. CLASSIFY PROGRAMMING AND SPOKEN LANGUAGES
# --------------------------------

def is_programming_language_list(line):

    items = [
        item.strip().lower()
        for item in line.split(",")
    ]

    if len(items) < 2:
        return False

    return all(
        item in PROGRAMMING_LANGUAGE_NAMES
        for item in items
    )


def extract_inline_spoken_languages(line, sections):

    match = re.search(
        r"(?:^|\|)\s*(?:spoken\s+)?languages?\s*:\s*([^|]+)",
        line,
        re.IGNORECASE
    )

    if not match:
        return line

    language_value = match.group(1).strip()

    if language_value:
        sections["Languages"].append(language_value)

    remaining = (
        line[:match.start()] + " " + line[match.end():]
    )

    return remaining.strip(" |,")


# --------------------------------
# 6. RESUME SECTION EXTRACTION
# --------------------------------

def extract_sections(lines, candidate_name=""):

    section_names = [
        "Summary",
        "Skills",
        "Education",
        "Experience",
        "Projects",
        "Certifications",
        "Achievements",
        "Personal Details",
        "Declaration",
        "Languages",
        "Other"
    ]

    sections = {
        name: [] for name in section_names
    }

    current_section = "Other"

    education_noise = {
        "institution board university",
        "institution board",
        "qualification",
        "year",
        "score",
        "degree institution year score"
    }

    certification_words = (
        "certificate",
        "certification",
        "certified",
        "coursera",
        "nptel",
        "training",
        "course"
    )

    achievement_words = (
        "finalist",
        "winner",
        "award",
        "hackathon",
        "achievement",
        "competition",
        "rank holder",
        "recognition",
        "prize"
    )

    for raw_line in lines:

        line = clean_text(raw_line)

        if not line:
            continue

        normalized_line = normalize(line)
        lower_line = line.lower()

        # Skip repeated candidate name.

        if (
            candidate_name
            and normalized_line == normalize(candidate_name)
        ):
            continue

        # Ignore an orphaned PDF text fragment.

        if normalized_line == "days":
            continue

        # Split programming languages and spoken languages.

        language_label = re.search(
            r"\bLanguages\s+Known\b",
            line,
            re.IGNORECASE
        )

        if current_section == "Languages" and language_label:

            before_label = line[
                :language_label.start()
            ].strip(" |,:-")

            after_label = line[
                language_label.end():
            ].strip(" |,:-")

            if before_label:

                if is_programming_language_list(before_label):
                    sections["Skills"].append(before_label)

                else:
                    sections["Languages"].append(before_label)

            if after_label:
                sections["Languages"].append(after_label)

            continue

        # Detect section headings.

        detected_section, remaining_content = detect_heading(line)

        if detected_section:

            current_section = detected_section

            if remaining_content:
                line = remaining_content

            else:
                continue

        # Handle combined section headings.

        if "certifications and achievements" in normalized_line:

            current_section = "Certifications"
            continue

        if "internship and academic projects" in normalized_line:

            current_section = "Experience"
            continue

        if "personal details and declaration" in normalized_line:

            current_section = "Personal Details"
            continue

        # Detect declaration text.

        if re.search(
            r"\b(i hereby declare|i solemnly declare)\b",
            line,
            re.IGNORECASE
        ):

            current_section = "Declaration"

        # Route achievements separately.

        if current_section == "Certifications":

            if any(
                word in lower_line
                for word in achievement_words
            ):

                current_section = "Achievements"

        # Detect project descriptions.

        if (
            current_section == "Experience"
            and re.search(
                r"\b(mini[- ]project|final year project|academic project)\b",
                line,
                re.IGNORECASE
            )
        ):

            current_section = "Projects"

        # Recognize skill-category labels.

        if ":" in line:

            label = normalize(
                line.split(":", 1)[0]
            )

            skill_label_words = {
                "web and backend",
                "tools and databases",
                "core subjects",
                "programming languages",
                "finance and tax",
                "erp and software",
                "technical skills",
                "technical tools",
                "software and tools"
            }

            if label in skill_label_words:
                current_section = "Skills"

        # Extract inline spoken-language values.

        line = extract_inline_spoken_languages(
            line,
            sections
        )

        if not line:
            continue

        # Move programming-language lists to Skills.

        if (
            current_section == "Languages"
            and is_programming_language_list(line)
        ):

            sections["Skills"].append(line)
            continue

        # Move location lines to Personal Details.

        if re.match(
            r"^location\s*:",
            line,
            re.IGNORECASE
        ):

            current_section = "Personal Details"

        # Detect address and salary details.

        if re.match(
            r"^(permanent address|current address|address|"
            r"current ctc|expected ctc|notice period)\s*:?",
            line,
            re.IGNORECASE
        ):

            current_section = "Personal Details"

        # Remove contact details already extracted separately.

        if re.search(
            r"(e-mail\s*:|email\s*:|phone\s*:|mobile\s*:|"
            r"linkedin\.com|github\.com)",
            line,
            re.IGNORECASE
        ):

            continue

        # Remove education table-heading noise.

        if (
            current_section == "Education"
            and normalize(line) in education_noise
        ):

            continue

        # Avoid retaining repeated section headings.

        if normalize(line) in HEADING_MAP:
            continue

        sections[current_section].append(line)

    # Remove duplicate and empty lines.

    final_sections = {}

    for category, content in sections.items():

        cleaned = []
        seen = set()

        for item in content:

            item = clean_text(item)

            if item and item not in seen:

                cleaned.append(item)
                seen.add(item)

        final_sections[category] = "\n".join(cleaned)

    return final_sections

# --------------------------------
# 7. PDF TEXT EXTRACTION
# --------------------------------

def extract_pdf_text(pdf_path):

    all_text = []

    try:

        document = pymupdf.open(pdf_path)

        for page in document:

            page_text = page.get_text("text")

            if page_text:
                all_text.append(page_text)

        document.close()

    except Exception as error:

        print("Error reading PDF:", pdf_path)
        print("Reason:", error)

        return ""

    return "\n".join(all_text)


# --------------------------------
# 8. EMAIL EXTRACTION
# --------------------------------

def extract_email(text):

    pattern = (
        r"\b[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return ""


# --------------------------------
# 9. PHONE NUMBER EXTRACTION
# --------------------------------

def extract_phone(text):

    pattern = (
        r"(?<!\d)"
        r"(?:\+?\d{1,3}[\s.-]?)?"
        r"(?:\(?\d{2,5}\)?[\s.-]?)?"
        r"\d{5}[\s.-]?\d{5}"
        r"(?!\d)"
    )

    matches = re.findall(pattern, text)

    for phone in matches:

        digits = re.sub(r"\D", "", phone)

        if 10 <= len(digits) <= 13:
            return phone.strip()

    return ""


# --------------------------------
# 10. CANDIDATE NAME EXTRACTION
# --------------------------------

def extract_name(lines, email=""):

    ignored_words = [
        "resume",
        "curriculum vitae",
        "career objective",
        "professional summary",
        "profile summary",
        "technical skills",
        "work experience",
        "education",
        "academic qualifications",
        "personal details",
        "contact details",
        "projects",
        "certifications",
        "declaration"
    ]

    for raw_line in lines[:15]:

        line = clean_text(raw_line)

        if not line:
            continue

        normalized = normalize(line)

        if any(
            word in normalized
            for word in ignored_words
        ):
            continue

        if "@" in line:
            continue

        if re.search(r"\d", line):
            continue

        if re.search(
            r"https?://|www\.|linkedin|github",
            line,
            re.IGNORECASE
        ):
            continue

        if len(line.split()) > 5:
            continue

        if len(line) < 3:
            continue

        if not re.fullmatch(
            r"[A-Za-z][A-Za-z .'-]*",
            line
        ):
            continue

        return line.strip()

    return ""


# --------------------------------
# 11. PROCESS ONE RESUME
# --------------------------------

def process_resume(pdf_path):

    print("Processing:", os.path.basename(pdf_path))

    text = extract_pdf_text(pdf_path)

    if not text.strip():

        print("No readable text found in this PDF.")

        return None

    lines = [
        clean_text(line)
        for line in text.splitlines()
        if clean_text(line)
    ]

    email = extract_email(text)

    phone = extract_phone(text)

    name = extract_name(
        lines,
        email
    )

    sections = extract_sections(
        lines,
        name
    )

    resume_data = {
        "file": os.path.basename(pdf_path),
        "name": name,
        "phone": phone,
        "email": email,
        "sections": sections
    }

    return resume_data


# --------------------------------
# 12. PROCESS ALL RESUMES
# --------------------------------

def process_all_resumes():

    if not os.path.isdir(FOLDER_PATH):

        print("Resume folder not found:")
        print(FOLDER_PATH)

        return

    all_resumes = []

    pdf_files = [
        file_name
        for file_name in os.listdir(FOLDER_PATH)
        if file_name.lower().endswith(".pdf")
    ]

    if not pdf_files:

        print("No PDF resumes found in the folder.")

        return

    for file_name in pdf_files:

        pdf_path = os.path.join(
            FOLDER_PATH,
            file_name
        )

        resume_data = process_resume(pdf_path)

        if resume_data:
            all_resumes.append(resume_data)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            all_resumes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nResume processing completed!")

    print("Total resumes:", len(all_resumes))

    print("JSON saved at:", OUTPUT_FILE)


# --------------------------------
# 13. MAIN PROGRAM
# --------------------------------

if __name__ == "__main__":

    process_all_resumes()


