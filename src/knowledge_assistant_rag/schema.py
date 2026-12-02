from dataclasses import dataclass


@dataclass
class Document:
    """Represent a document extracted from a source file."""

    source: str
    page: int
    content: str
