import logging
import pdfplumber

logger = logging.getLogger(__name__)


def extract_slides_text(pdf_path: str) -> list[dict]:
    """Extract text per page and return a slide-like structure."""
    slides = []
    with pdfplumber.open(pdf_path) as pdf:
        for idx, page in enumerate(pdf.pages, start=1):
            text = (page.extract_text() or "").strip()
            slides.append({"slide_number": idx, "text": text})

    logger.info("Extracted %s slide(s) from PDF", len(slides))
    return slides
