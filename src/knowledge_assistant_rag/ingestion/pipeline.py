from pathlib import Path

from knowledge_assistant_rag.ingestion.pdf_loader import load_pdf
from knowledge_assistant_rag.schema import Document

"""data_dir = Path("data/raw")"""


def run_ingestion(data_dir: Path) -> list[Document]:
    """Run the complete PDF ingestion pipeline."""

    files = discover_files(data_dir)
    pdf_files = filter_pdf_files(files)
    documents = load_documents(pdf_files)

    return documents


def discover_files(data_dir: Path) -> list[Path]:
    """Discover all files recursively in a directory."""

    files = [file_path for file_path in data_dir.rglob("*") if file_path.is_file()]

    return sorted(files)


def filter_pdf_files(files: list[Path]) -> list[Path]:
    """Keep only PDF files from a list of paths."""

    return [file_path for file_path in files if file_path.suffix.lower() == ".pdf"]


def load_documents(pdf_files: list[Path]) -> list[Document]:
    """Load and aggregate documents from multiple PDF files."""

    documents: list[Document] = []

    for file_path in pdf_files:
        loaded_documents = load_pdf(file_path)
        documents.extend(loaded_documents)

    return documents
