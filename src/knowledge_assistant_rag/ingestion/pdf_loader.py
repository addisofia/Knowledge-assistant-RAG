from pathlib import Path

import pymupdf

from knowledge_assistant_rag.schema import Document


def load_pdf(file_path: Path) -> list[Document]:
    """Extract text from a PDF, page by page."""

    documents: list[Document] = []

    with pymupdf.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if not text:
                continue

            documents.append(
                Document(
                    source=file_path.name,
                    page=page_number,
                    content=text,
                )
            )

    return documents
