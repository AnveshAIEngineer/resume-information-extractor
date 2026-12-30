import spaces
import gradio as gr
from pypdf import PdfReader

from resume_extractor import extract_resume_information


# ============================================================
# PDF TEXT EXTRACTION
# ============================================================

def extract_text_from_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# ============================================================
# RESUME EXTRACTION
# ============================================================
@spaces.GPU
def extract_resume(pdf_file):

    if pdf_file is None:
        raise gr.Error("Please upload a PDF resume.")

    try:

        resume_text = extract_text_from_pdf(pdf_file)

        if not resume_text.strip():
            raise gr.Error(
                "No readable text was found in this PDF. "
                "Please upload a text-based resume."
            )

        result = extract_resume_information(resume_text)

        return result

    except gr.Error:
        raise

    except ValueError as error:
        raise gr.Error(str(error))

    except Exception as error:
        raise gr.Error(
            f"Unable to process the resume: {error}"
        )


# ============================================================
# CUSTOM CSS
# ============================================================

custom_css = """

/* ============================================================
   GLOBAL
   ============================================================ */

body {
    margin: 0 !important;
    padding: 0 !important;

    background: #0b1120 !important;
}

.gradio-container {
    width: 100% !important;
    max-width: none !important;
    min-height: 100vh !important;

    margin: 0 !important;
    padding: 0 40px !important;

    background: #0b1120 !important;
    color: #e5e7eb !important;

    font-family:
        Inter,
        system-ui,
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif !important;
}

html {
    background: #0b1120 !important;
}

body,
.gradio-container {
    min-width: 100% !important;
}

/* Prevent default Gradio white backgrounds */

.gradio-container .block,
.gradio-container .block-border,
.gradio-container .panel,
.gradio-container .form,
.gradio-container .gap,
.gradio-container .wrap {
    background: transparent !important;
}


/* ============================================================
   HEADER
   ============================================================ */

.header {
    padding: 35px 10px 28px 10px;
    text-align: center;
}

.header-badge {
    display: inline-block;

    padding: 6px 13px;
    margin-bottom: 14px;

    border-radius: 999px;

    background: #172554;
    border: 1px solid #1d4ed8;

    color: #93c5fd;

    font-size: 12px;
    font-weight: 600;

    letter-spacing: 0.5px;
}

.header-title {
    font-size: 38px;
    font-weight: 800;

    letter-spacing: -1px;

    color: #f8fafc;

    margin-bottom: 10px;
}

.header-subtitle {
    max-width: 650px;

    margin: auto;

    color: #94a3b8;

    font-size: 15px;
    line-height: 1.7;
}


/* ============================================================
   CARDS
   ============================================================ */

.card {
    background: #111827 !important;

    border: 1px solid #1f2937 !important;

    border-radius: 18px !important;

    padding: 24px !important;

    min-height: 430px !important;

    height: 100% !important;
}

.card > *,
.card .block,
.card .form,
.card .panel,
.card .wrap {
    background: transparent !important;
}

.card-title {
    color: #f8fafc !important;

    font-size: 17px;

    font-weight: 700;

    margin-bottom: 5px;
}

.card-description {
    color: #94a3b8 !important;

    font-size: 13px;

    line-height: 1.6;

    margin-bottom: 20px;
}


/* ============================================================
   UPLOAD AREA
   ============================================================ */

.upload-area {
    background: #0f172a !important;

    border: 2px dashed #334155 !important;

    border-radius: 14px !important;

    min-height: 220px !important;

    overflow: hidden !important;
}

.upload-area > div {
    background: #0f172a !important;
}

.upload-area:hover {
    border-color: #3b82f6 !important;
}

.upload-area label {
    color: #cbd5e1 !important;
}

.upload-area span,
.upload-area p {
    color: #94a3b8 !important;
}

.upload-area button {
    background: #1e293b !important;

    color: #cbd5e1 !important;

    border: 1px solid #334155 !important;
}


/* ============================================================
   EXTRACT BUTTON
   ============================================================ */

.extract-button {
    width: 100% !important;

    min-height: 50px !important;

    margin-top: 16px !important;

    border-radius: 10px !important;

    border: none !important;

    background: #2563eb !important;

    color: white !important;

    font-size: 15px !important;

    font-weight: 700 !important;
}

.extract-button:hover {
    background: #1d4ed8 !important;
}


/* ============================================================
   FEATURES
   ============================================================ */

.feature {
    display: flex;

    align-items: center;

    gap: 10px;

    padding: 9px 0;

    color: #cbd5e1 !important;

    font-size: 13px;
}

.feature-icon {
    color: #60a5fa !important;

    font-weight: bold;
}


/* ============================================================
   JSON OUTPUT
   ============================================================ */

.output-area {
    background: #0f172a !important;

    border: 1px solid #1f2937 !important;

    border-radius: 12px !important;

    min-height: 220px !important;

    overflow: hidden !important;
}

.output-area *,
.output-area .wrap,
.output-area .block,
.output-area .form {
    background: #0f172a !important;

    color: #e2e8f0 !important;
}

.output-area label {
    color: #94a3b8 !important;
}

.json-container {
    background: #0f172a !important;
}

.json-container * {
    background: #0f172a !important;

    color: #e2e8f0 !important;
}


/* ============================================================
   LABELS
   ============================================================ */

label {
    color: #cbd5e1 !important;
}

.label-wrap {
    background: transparent !important;
}


/* ============================================================
   INFO BAR
   ============================================================ */

.info-bar {
    margin-top: 18px;

    padding: 13px 15px;

    border-radius: 10px;

    background: #0f172a !important;

    border: 1px solid #1e293b !important;

    color: #94a3b8 !important;

    font-size: 12px;

    line-height: 1.6;
}


/* ============================================================
   FOOTER
   ============================================================ */

.footer {
    text-align: center;

    padding: 30px 10px 15px 10px;

    color: #64748b !important;

    font-size: 12px;

    line-height: 1.7;
}

.footer strong {
    color: #94a3b8 !important;
}


/* ============================================================
   MOBILE RESPONSIVENESS
   ============================================================ */

@media (max-width: 768px) {

    .gradio-container {
        padding: 0 15px !important;
    }

    .header-title {
        font-size: 28px;
    }

    .header-subtitle {
        font-size: 14px;
    }

    .card {
        padding: 18px !important;
    }

}
"""


# ============================================================
# GRADIO APPLICATION
# ============================================================

with gr.Blocks(
    title="Resume Intelligence | AI Resume Extractor",
    fill_width=True
) as demo:


    # ========================================================
    # HEADER
    # ========================================================

    gr.HTML(
        """
        <div class="header">

            <div class="header-badge">
                AI-POWERED RESUME INTELLIGENCE
            </div>

            <div class="header-title">
                Resume Information Extractor
            </div>

            <div class="header-subtitle">
                Upload a resume and automatically extract
                structured candidate information, professional
                skills, and experience using an LLM-powered
                extraction pipeline.
            </div>

        </div>
        """
    )


    # ========================================================
    # MAIN APPLICATION
    # ========================================================

    with gr.Row(equal_height=True):


        # ====================================================
        # LEFT PANEL
        # ====================================================

        with gr.Column(scale=5):

            with gr.Column(elem_classes="card"):

                gr.HTML(
                    """
                    <div class="card-title">
                        Upload Resume
                    </div>

                    <div class="card-description">
                        Upload a candidate resume in PDF format.
                        The document will be processed automatically.
                    </div>
                    """
                )


                resume_file = gr.File(
                    label="Resume PDF",

                    file_types=[".pdf"],

                    type="filepath",

                    elem_classes="upload-area"
                )


                extract_button = gr.Button(
                    "Extract Information",

                    variant="primary",

                    elem_classes="extract-button"
                )


                gr.HTML(
                    """
                    <div style="margin-top:22px;">

                        <div
                            class="card-title"
                            style="
                                font-size:14px;
                                margin-bottom:8px;
                            "
                        >
                            Extraction capabilities
                        </div>


                        <div class="feature">

                            <span class="feature-icon">
                                ✓
                            </span>

                            Candidate name and contact information

                        </div>


                        <div class="feature">

                            <span class="feature-icon">
                                ✓
                            </span>

                            Technical and professional skills

                        </div>


                        <div class="feature">

                            <span class="feature-icon">
                                ✓
                            </span>

                            Total professional experience

                        </div>


                        <div class="feature">

                            <span class="feature-icon">
                                ✓
                            </span>

                            Structured JSON output

                        </div>

                    </div>
                    """
                )


        # ====================================================
        # RIGHT PANEL
        # ====================================================

        with gr.Column(scale=7):

            with gr.Column(elem_classes="card"):

                gr.HTML(
                    """
                    <div class="card-title">
                        Extracted Information
                    </div>

                    <div class="card-description">
                        Structured information extracted from
                        the uploaded resume.
                    </div>
                    """
                )


                output = gr.JSON(
                    label="Candidate Profile",

                    elem_classes="output-area"
                )


                gr.HTML(
                    """
                    <div class="info-bar">

                        <strong>
                            Privacy & reliability:
                        </strong>

                        The system extracts information explicitly
                        available in the resume and applies
                        validation checks before returning
                        the result.

                    </div>
                    """
                )


    # ========================================================
    # FOOTER
    # ========================================================

    gr.HTML(
        """
        <div class="footer">

            <strong>
                Resume Information Extractor
            </strong>

            <br>

            LLM Extraction ·
            Pydantic Validation ·
            Guardrails ·
            Redis Caching ·
            Langfuse Observability

            <br><br>

            Built as an LLM application engineering project.

            Results should be reviewed before professional use.

        </div>
        """
    )


    # ========================================================
    # BUTTON ACTION
    # ========================================================

    extract_button.click(
        fn=extract_resume,

        inputs=resume_file,

        outputs=output
    )


# ============================================================
# LAUNCH
# ============================================================

if __name__ == "__main__":

    demo.launch(
        theme=gr.themes.Base(
            primary_hue="blue",
            secondary_hue="slate",
            neutral_hue="slate"
        ),

        css=custom_css
    )