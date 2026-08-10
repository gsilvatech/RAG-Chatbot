from pypdf import PdfReader

def read_pdf(file_path: str) -> str:
    """Reads a PDF from a given local file path and extracts its text."""

    reader = PdfReader(file_path)
    parts: list[str] = []

    for page in reader.pages:
        # Extracts text from the page. If None, returns an empty string.
        text = page.extract_text() or ""

        if text:
            parts.append(text)

    # Joins all pages with a newline separator
    return "\n".join(parts)