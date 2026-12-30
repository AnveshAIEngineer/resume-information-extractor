from dotenv import load_dotenv
import os

from pydantic import BaseModel
from typing import List, Union
from langchain_core.runnables import RunnablePassthrough
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from cache import get_cached_result, set_cached_result
from observability import trace_resume_extraction
from langfuse import get_client
from langfuse.langchain import CallbackHandler

from guardrails import (
    validate_resume_input,
    validate_resume_relevance,
    validate_resume_output
)


load_dotenv()
langfuse = get_client()
langfuse_handler = CallbackHandler()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)

class ContactInformation(BaseModel):
    name: str
    email: str
    phone: str

contact_parser = PydanticOutputParser(
    pydantic_object=ContactInformation
)

class SkillsInformation(BaseModel):
    skills: list[str]

skills_parser = PydanticOutputParser(
    pydantic_object=SkillsInformation
)

class ExperienceInformation(BaseModel):
    total_experience_years: Union[float, str]

experience_parser = PydanticOutputParser(
    pydantic_object=ExperienceInformation
)

experience_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a Resume Experience Extraction system.

Extract the candidate's total professional experience from the resume.

Rules:
- Extract only information explicitly present in the resume.
- Do not hallucinate or infer experience.
- If total experience is explicitly mentioned, return only the numeric value.
- Do not include words such as "years".
- If total experience is not mentioned or cannot be determined, return "not_available".
- Return only the required structured format.

{format_instructions}"""
    ),
    (
        "human",
        "Resume Text:\n{resume_text}"
    )
])

experience_chain = (
    {
        "resume_text": RunnablePassthrough(),
        "format_instructions": lambda _: experience_parser.get_format_instructions()
    }
    | experience_prompt
    | llm
    | experience_parser
)


skills_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a Resume Skills Extraction system.

Extract all skills that are explicitly mentioned in the resume.

Rules:
- Extract only explicitly mentioned skills.
- Do not infer or invent skills.
- Include technical and professional skills if explicitly mentioned.
- Do not add explanations.
- Return the skills only in the required structured format.

{format_instructions}"""
    ),
    (
        "human",
        "Resume Text:\n{resume_text}"
    )
])

skills_chain = (
    {
        "resume_text": RunnablePassthrough(),
        "format_instructions": lambda _: skills_parser.get_format_instructions()
    }
    | skills_prompt
    | llm
    | skills_parser
)

contact_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a Resume Contact Information Extraction system.

Extract only the following information from the resume:
- name
- email
- phone

Rules:
- Extract only information explicitly present in the resume.
- Do not hallucinate or invent information.
- If phone number is missing, return "not_available".
- Return the email as plain text only.
- Do not return Markdown links or mailto links.

Return the information in the required structured format.

{format_instructions}"""
    ),
    (
        "human",
        "Resume Text:\n{resume_text}"
    )
])

contact_chain = (
    {
        "resume_text": RunnablePassthrough(),
        "format_instructions": lambda _: contact_parser.get_format_instructions()
    }
    | contact_prompt
    | llm
    | contact_parser
)

class ResumeInformation(BaseModel):
    name: str
    email: str
    phone: str
    skills: list[str]
    total_experience_years: Union[float, str]

resume_parser = PydanticOutputParser(
    pydantic_object=ResumeInformation
)

resume_extraction_chain = RunnableParallel(
    contact=contact_chain,
    skills=skills_chain,
    experience=experience_chain
)

def combine_resume_information(results):
    return ResumeInformation(
        name=results["contact"].name,
        email=results["contact"].email,
        phone=results["contact"].phone,
        skills=results["skills"].skills,
        total_experience_years=results["experience"].total_experience_years
    )

final_resume_chain = (
    resume_extraction_chain
    | combine_resume_information
)

def extract_resume_information(resume_text: str) -> dict:

    # Input guardrails
    resume_text = validate_resume_input(resume_text)
    resume_text = validate_resume_relevance(resume_text)

    # Check Redis cache
    cached_result = get_cached_result(resume_text)

    if cached_result:
        print("Cache hit: Returning cached result.")
        return cached_result

    print("Cache miss: Running LLM extraction.")

    # LLM extraction
    result = final_resume_chain.invoke(
        resume_text,
        config={
            "callbacks": [langfuse_handler]
        }
    )

    langfuse_handler.flush()

    # Output guardrail
    validated_result = validate_resume_output(result)

    # Store result in Redis
    set_cached_result(resume_text, validated_result)

    return validated_result

if __name__ == "__main__":

    resume_text = """
    John Doe
    john.doe@gmail.com

    Python Developer with 3.5 years of professional experience.

    Skills:
    Python, SQL, Django, Machine Learning
    """

    result = trace_resume_extraction(
        resume_text,
        extract_resume_information
    )

    print(result)