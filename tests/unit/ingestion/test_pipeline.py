from pathlib import Path

import pymupdf

from knowledge_assistant_rag.ingestion.pipeline import (
    discover_files,
    filter_pdf_files,
    load_documents,
    run_ingestion,
)


def test_discover_files_recursively(tmp_path: Path) -> None:
    data_dir = tmp_path / "data"

    docker_dir = data_dir / "Docker"
    linux_dir = data_dir / "linux"

    docker_dir.mkdir(parents=True)
    linux_dir.mkdir(parents=True)

    (docker_dir / "guide.pdf").touch()
    (linux_dir / "guide.md").touch()

    files = discover_files(data_dir)

    assert len(files) == 2
    assert files == sorted(files)


def test_filter_pdf_files() -> None:
    files = [
        Path("data/raw/guide.pdf"),
        Path("data/raw/guide.md"),
        Path("data/raw/network.PDF"),
        Path("data/raw/readme.txt"),
    ]

    pdf_files = filter_pdf_files(files)

    assert len(pdf_files) == 2
    assert pdf_files == [
        Path("data/raw/guide.pdf"),
        Path("data/raw/network.PDF"),
    ]


def test_load_documents_aggregates_multiple_pdfs(tmp_path: Path) -> None:
    pdf1 = tmp_path / "linux.pdf"
    pdf2 = tmp_path / "network.pdf"

    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Linux troubleshooting")
        pdf.save(pdf1)

    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Network troubleshooting")
        pdf.save(pdf2)

    documents = load_documents([pdf1, pdf2])

    assert len(documents) == 2
    assert documents[0].source == "linux.pdf"
    assert documents[1].source == "network.pdf"
    assert "Linux troubleshooting" in documents[0].content
    assert "Network troubleshooting" in documents[1].content


def test_run_ingestion_processes_pdf_files(tmp_path: Path) -> None:
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    pdf_path = data_dir / "linux.pdf"

    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Linux troubleshooting")
        pdf.save(pdf_path)

    documents = run_ingestion(data_dir)

    assert len(documents) == 1
    assert documents[0].source == "linux.pdf"
    assert documents[0].page == 1
    assert "Linux troubleshooting" in documents[0].content
