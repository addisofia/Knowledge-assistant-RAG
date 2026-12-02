from pathlib import Path

import pymupdf
import pytest

from knowledge_assistant_rag.ingestion.pdf_loader import load_pdf


def test_load_pdf_extracts_text_and_metadata(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample.pdf"

    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Diagnostic Linux server")
        pdf.save(pdf_path)

    documents = load_pdf(pdf_path)

    assert len(documents) == 1
    assert documents[0].source == "sample.pdf"
    assert documents[0].page == 1
    assert "Diagnostic Linux server" in documents[0].content


def test_load_pdf_returns_empty_list_for_empty_pdf(
    tmp_path: Path,
) -> None:
    pdf_path = tmp_path / "empty.pdf"

    with pymupdf.open() as pdf:
        pdf.new_page()
        pdf.save(pdf_path)

    documents = load_pdf(pdf_path)

    assert documents == []


def test_load_pdf_skips_empty_pages(tmp_path: Path) -> None:
    pdf_path = tmp_path / "multiple_pages.pdf"

    with pymupdf.open() as pdf:
        pdf.new_page()
        page = pdf.new_page()
        page.insert_text((72, 72), "Linux troubleshooting")
        pdf.save(pdf_path)

    documents = load_pdf(pdf_path)

    assert len(documents) == 1
    assert documents[0].page == 2


def test_load_pdf_raises_error_if_file_does_not_exist(
    tmp_path: Path,
) -> None:
    pdf_path = tmp_path / "missing.pdf"

    with pytest.raises(pymupdf.FileNotFoundError):
        load_pdf(pdf_path)


def test_load_pdf_raises_error_for_invalid_pdf(
    tmp_path: Path,
) -> None:
    pdf_path = tmp_path / "invalid.pdf"
    pdf_path.write_text("This is not a PDF", encoding="utf-8")

    with pytest.raises(pymupdf.FileDataError):
        load_pdf(pdf_path)
