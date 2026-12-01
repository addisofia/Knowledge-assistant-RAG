
from pathlib import Path

import pymupdf


def load_pdf(file_path: Path) -> list[dict[str, str | int]]:
    """Extract text from a PDF, page by page."""

    documents: list[dict[str, str | int]] = []

    with pymupdf.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if not text:
                continue

            documents.append(
                {
                    "source": file_path.name,
                    "page": page_number,
                    "content": text,
                }
            )

    return documents