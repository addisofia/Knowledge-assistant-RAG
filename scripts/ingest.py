from pathlib import Path

from knowledge_assistant_rag.ingestion.pipeline import run_ingestion

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"


def main() -> None:
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    documents = run_ingestion(DATA_DIR)

    print(f"Ingestion completed: {len(documents)} documents loaded.")


if __name__ == "__main__":
    main()
