from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class Document:
    """
    Represents one point inside our vector database.
    """

    id: int
    text: str
    vector: List[float]
    metadata: Dict[str, Any]

    def __str__(self):
        return (
            f"Document("
            f"id={self.id}, "
            f"text='{self.text}', "
            f"vector={self.vector}, "
            f"metadata={self.metadata}"
            f")"
        )