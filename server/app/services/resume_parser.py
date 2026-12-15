from io import BytesIO
import re

from pypdf import PdfReader

from app.schemas.truth_engine import ResumeParseResponse

KNOWN_SKILLS = [
    "Python",
    "TypeScript",
    "JavaScript",
    "Java",
    "Go",
    "C++",
    "React",
    "Next.js",
    "Node.js",
    "FastAPI",
    "Django",
    "Spring Boot",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Redis",
    "Docker",
    "Kubernetes",
    "AWS",
    "GCP",
    "Azure",
    "GraphQL",
    "Kafka",
    "PyTorch",
    "TensorFlow",
    "SQL",
    "Git",
    "Tailwind CSS",
]


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes using PyMuPDF first, falling back to pypdf."""
    try:
        import fitz  # PyMuPDF

        with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
            return "\n".join(page.get_text("text") for page in doc).strip()
    except Exception:
        reader = PdfReader(BytesIO(pdf_bytes))
        return "\n".join((page.extract_text() or "") for page in reader.pages).strip()


def parse_resume_bytes(pdf_bytes: bytes) -> ResumeParseResponse:
    """Parse a PDF resume into raw text, detected skills, and likely graduation year."""
    text = extract_text_from_pdf(pdf_bytes)
    lowered = text.lower()

    extracted_skills = [
        skill
        for skill in KNOWN_SKILLS
        if re.search(rf"(?<![a-z0-9]){re.escape(skill.lower())}(?![a-z0-9])", lowered)
    ]

    # Look for recent/upcoming graduation years near education keywords or standalone 202x
    year_matches = [int(y) for y in re.findall(r"\b(20[1-3][0-9])\b", text)]
    detected_grad_year = max(year_matches) if year_matches else None

    return ResumeParseResponse(
        char_count=len(text),
        extracted_skills=extracted_skills,
        detected_grad_year=detected_grad_year,
        raw_text_preview=text[:1500],
    )
