from pathlib import Path

import pymupdf

from knowledge_assistant_rag.ingestion.pdf_loader import load_pdf


def test_load_pdf_extracts_text_and_metadata(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample.pdf"

    # Create a temporary PDF for the test
    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Diagnostic Linux server")
        pdf.save(pdf_path)

    # Execute the PDF loader
    documents = load_pdf(pdf_path)

    # Verify the extracted data
    assert len(documents) == 1
    assert documents[0]["source"] == "sample.pdf"
    assert documents[0]["page"] == 1

    content = documents[0]["content"]
    assert isinstance(content, str)
    assert "Diagnostic Linux server" in content