from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

langfuse = get_client()


def trace_resume_extraction(resume_text, extraction_function):

    with langfuse.start_as_current_observation(
        as_type="span",
        name="resume-extraction"
    ) as span:

        span.update(
            input=resume_text
        )

        result = extraction_function(resume_text)

        span.update(
            output=result
        )

        return result