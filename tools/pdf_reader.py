import fitz  # PyMuPDF


def extract_pdf_text(pdf_path: str) -> str:
    """
    Extract all readable text from a PDF file.

    Args:
        pdf_path (str): Path to the PDF file.

    Returns:
        str: Combined text from all pages.

    Raises:
        ValueError: If no readable text is found.
    """

    document = fitz.open(pdf_path)

    text = []

    for page in document:
        page_text = page.get_text()
        if page_text:
            text.append(page_text)

    document.close()

    combined_text = "\n".join(text).strip()

    if not combined_text:
        raise ValueError(
            "No readable text found in the PDF. The document may be scanned or empty."
        )

    return combined_text