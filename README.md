---
title: Resume Information Extractor
emoji: 📄
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: "6.34.0"
python_version: "3.12"
app_file: app.py
pinned: false
---

# Resume Information Extractor

An LLM-powered application that extracts structured candidate information from resumes in PDF format. The system combines **LangChain, Google Gemini, Pydantic structured output, guardrails, Redis caching, Langfuse observability, automated evaluation, and Gradio** into an end-to-end resume processing pipeline.

## Live Demo

🚀 **Try the deployed application:** https://huggingface.co/spaces/anveshhirve14/resume-information-extractor

## Deployment

The application is deployed on **Hugging Face Spaces** using the **ZeroGPU** runtime. The production deployment uses environment-based secrets for Gemini, Langfuse, and Upstash Redis.

## Overview

Resume information is often stored in unstructured formats such as PDF documents, making it difficult to process candidate information automatically.

This project converts unstructured resume text into structured information including:

- Candidate name
- Email
- Phone number
- Skills
- Total years of experience

The application also includes input validation, relevance checks, output validation, caching, observability, and evaluation to make the extraction pipeline more reliable and production-oriented.

## Key Features

### 1. LLM-Based Information Extraction

Uses **Google Gemini** through LangChain to extract structured information from resume text.

The extraction pipeline separates the task into multiple components:

- Contact information extraction
- Skills extraction
- Experience extraction
- Final structured output generation

### 2. Structured Output with Pydantic

Pydantic models are used to enforce a consistent output schema.

Example:

```json
{
  "name": "Alex Morgan",
  "email": "alex.morgan@gmail.com",
  "phone": "+1 555-123-4567",
  "skills": [
    "Python",
    "SQL",
    "Machine Learning",
    "Docker"
  ],
  "total_experience_years": 3
}
```

This reduces unpredictable free-form LLM responses and provides validated structured data.

### 3. Resume Input Guardrails

The system validates input before sending it to the LLM.

Current guardrails include:

- Empty input detection
- Minimum resume length validation
- Resume relevance validation
- Required output field validation

For example, irrelevant text such as weather information is rejected instead of being processed by the LLM.

### 4. Redis Caching

The application uses **Redis** to cache previously processed resumes.

A SHA-256 hash of the resume text is used to generate a deterministic cache key.

```text
Resume Text
     ↓
SHA-256 Hash
     ↓
Redis Cache Key
     ↓
Cached Result
```

If the same resume is submitted again, the system can return the cached result instead of making another LLM request.

This helps reduce:

- LLM API calls
- Response latency
- Processing cost

### 5. Langfuse Observability

**Langfuse** is integrated to monitor the LLM extraction pipeline.

The traces provide visibility into:

- LLM calls
- Input/output
- Token usage
- Cost
- Execution hierarchy
- Extraction spans

This makes it easier to debug and evaluate the LLM workflow.

### 6. Automated Evaluation

The project includes an evaluation pipeline containing multiple resume test cases.

Current evaluation includes:

- Complete resume
- Missing phone number
- Missing experience
- Different experience formats
- Multiple skills

The current test set evaluates:

- Name
- Email
- Phone
- Skills
- Total experience

### Evaluation Result

The current evaluation achieved:

**100% field-level accuracy across 25 evaluated fields in the current 5-case test set.**

> Note: This result represents the current evaluation dataset and should not be interpreted as a guarantee of 100% accuracy on unseen resumes.

### 7. Gradio Web Interface

The project includes a Gradio-based interface where users can:

1. Upload a resume PDF
2. Extract the resume text
3. Process the resume through the LLM pipeline
4. View the structured candidate information

## System Architecture

```text
                    ┌─────────────────────┐
                    │     Resume PDF      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    PDF Text         │
                    │    Extraction       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Input Guardrails  │
                    │                     │
                    │ Empty / Length /    │
                    │ Relevance Checks    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    Redis Cache      │
                    │                     │
                    │ Cache Hit?          │
                    └──────┬───────┬──────┘
                           │       │
                     Yes   │       │   No
                           │       │
                           ▼       ▼
                    ┌─────────┐  ┌──────────────────┐
                    │ Cached  │  │   Gemini LLM     │
                    │ Result  │  │   via LangChain  │
                    └────┬────┘  └────────┬─────────┘
                         │                │
                         │                ▼
                         │       ┌──────────────────┐
                         │       │ Structured       │
                         │       │ Extraction       │
                         │       └────────┬─────────┘
                         │                │
                         │                ▼
                         │       ┌──────────────────┐
                         │       │ Pydantic Output  │
                         │       │ Validation       │
                         │       └────────┬─────────┘
                         │                │
                         │                ▼
                         │       ┌──────────────────┐
                         │       │ Output           │
                         │       │ Guardrails       │
                         │       └────────┬─────────┘
                         │                │
                         └────────┬───────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │ Structured Resume  │
                       │ Information        │
                       └─────────────────────┘

                  ┌───────────────────────────┐
                  │        Langfuse           │
                  │ LLM Observability &       │
                  │ Tracing                   │
                  └───────────────────────────┘
```

## Extraction Pipeline

The core extraction workflow follows these steps:

```text
PDF Upload
    ↓
Text Extraction
    ↓
Input Validation
    ↓
Resume Relevance Check
    ↓
Redis Cache Lookup
    ↓
LLM Extraction
    ↓
Pydantic Validation
    ↓
Output Guardrails
    ↓
Cache Result
    ↓
Return Structured JSON
```

The extraction chains are executed using LangChain's runnable components, with parallel processing for independent information categories.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Structured Output | Pydantic |
| PDF Processing | pypdf |
| Interface | Gradio |
| Caching | Redis |
| Observability | Langfuse |
| Environment Management | python-dotenv |
| Testing / Evaluation | Custom evaluation pipeline |
| Deployment | Hugging Face Spaces (ZeroGPU) |
| Local Infrastructure | Docker (Redis) |
| Version Control | Git & GitHub |

## Project Structure

```text
resume-information-extractor/
│
├── Workflow/
│   └── Resume_Information_Extractor_Workflow.ipynb
│
├── app.py
│
├── resume_extractor.py
│
├── guardrails.py
│
├── cache.py
│
├── observability.py
│
├── evaluation.py
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

### File Description

| File | Purpose |
|---|---|
| `app.py` | Gradio web interface and PDF processing |
| `resume_extractor.py` | Core LLM extraction pipeline |
| `guardrails.py` | Input and output validation |
| `cache.py` | Redis caching functionality |
| `observability.py` | Langfuse tracing and monitoring |
| `evaluation.py` | Automated extraction evaluation |
| `Workflow/` | Notebook demonstrating the workflow |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes secrets and environment files |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AnveshAIEngineer/resume-information-extractor.git

cd resume-information-extractor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_BASE_URL=your_langfuse_base_url
```

Never commit the `.env` file to GitHub.

### 5. Start Redis

The application requires Redis for caching.

If Redis is running through Docker:

```bash
docker start resume-redis
```

If the container does not exist, create a Redis container:

```bash
docker run -d --name resume-redis -p 6379:6379 redis
```

### 6. Run the application

```bash
python app.py
```

The Gradio interface will be available through the local URL displayed in the terminal.

## Evaluation

The project includes a small automated evaluation suite designed to test extraction consistency across different resume formats.

### Test Categories

```text
Complete Resume
Missing Phone
Missing Experience
Different Experience Format
Multiple Skills
```

### Current Result

```text
Correct fields : 25/25
Field accuracy : 100.00%
```

The result represents performance on the current evaluation test set.

## Guardrail Testing

The project also evaluates whether invalid inputs are correctly rejected.

### Tested Cases

```text
Empty Input
    ↓
Rejected

Irrelevant Input
    ↓
Rejected
```

Example:

```text
Input does not appear to be a resume.
```

This prevents unnecessary LLM calls for clearly invalid inputs.

## Caching Strategy

The application generates a SHA-256 hash from the resume text:

```text
Resume Text
     ↓
SHA-256
     ↓
Unique Cache Key
     ↓
Redis
```

Cached results currently expire after:

```text
3600 seconds
```

or approximately one hour.

## Observability

Langfuse provides visibility into the LLM workflow.

A typical trace contains:

```text
resume-extraction
        │
        ├── Contact Extraction
        │       └── Gemini LLM
        │
        ├── Skills Extraction
        │       └── Gemini LLM
        │
        └── Experience Extraction
                └── Gemini LLM
```

This allows the application to monitor LLM behavior and investigate extraction issues.

## Engineering Considerations

This project was designed with several practical LLM application engineering concepts:

- Structured LLM outputs
- Input validation
- Output validation
- Prompt-based extraction
- Parallel LLM processing
- Response caching
- LLM observability
- Automated evaluation
- Environment-based secret management
- Modular project structure
- Docker-based Redis infrastructure

## Limitations

The current implementation has several limitations:

- PDF extraction quality depends on the PDF's text structure.
- Scanned/image-only resumes require OCR support.
- Extraction quality can vary across highly unusual resume formats.
- The current evaluation dataset is relatively small.
- Redis caching currently uses resume text hashing and a fixed expiration time.
- The system is designed for resume information extraction rather than complete applicant tracking system functionality.

## Future Improvements

Potential future improvements include:

- OCR support for scanned resumes
- Batch resume processing
- Additional structured fields
- Resume-to-job-description matching
- Candidate ranking
- Skill normalization
- Experience timeline extraction
- Duplicate candidate detection
- REST API deployment
- Authentication
- Production database integration
- Larger automated evaluation datasets
- Human-in-the-loop validation

## Disclaimer

This project is intended for **educational and portfolio purposes**.

Extracted information should be reviewed by a human before being used for hiring or other consequential decisions.

## Author

**Anvesh Hirve**

AI & Data Science Engineer | Machine Learning | Data Analytics | Generative AI

- GitHub: https://github.com/AnveshAIEngineer
- LinkedIn: https://www.linkedin.com/in/anvesh-hirve-873b90367/

---

⭐ If you find this project useful, consider giving the repository a star.
