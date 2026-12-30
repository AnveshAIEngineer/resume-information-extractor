def validate_resume_input(resume_text: str) -> str:

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if len(resume_text.strip()) < 50:
        raise ValueError("Resume text is too short to be a valid resume.")

    return resume_text.strip()

def validate_resume_relevance(resume_text: str) -> str:

    resume_keywords = [
        "experience",
        "skills",
        "education",
        "work",
        "project",
        "qualification",
        "resume",
        "developer",
        "engineer"
    ]

    text = resume_text.lower()

    if not any(keyword in text for keyword in resume_keywords):
        raise ValueError("Input does not appear to be a resume.")

    return resume_text

def validate_resume_output(result) -> dict:

    if not result.name:
        raise ValueError("Name is missing from the extracted output.")

    if not result.email:
        raise ValueError("Email is missing from the extracted output.")

    if not result.skills:
        raise ValueError("Skills are missing from the extracted output.")

    return result.model_dump()