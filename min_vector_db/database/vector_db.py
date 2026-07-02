from typing import Dict
from .document import Document


class VectorDB:

    def __init__(self):

        self.documents: Dict[int, Document] = {}

    def insert(self, document: Document):

        if document.id in self.documents:
            raise ValueError("Document already exists")

        self.documents[document.id] = document

    def update(self, document_id: int, **kwargs):

        if document_id not in self.documents:
            raise ValueError("Document not found")

        doc = self.documents[document_id]

        for key, value in kwargs.items():

            if hasattr(doc, key):

                setattr(doc, key, value)

    def delete(self, document_id: int):

        if document_id not in self.documents:
            raise ValueError("Document not found")

        del self.documents[document_id]

    def get(self, document_id: int):

        return self.documents.get(document_id)

    def display(self):

        print("=" * 60)

        print("Mini Vector Database")

        print("=" * 60)

        for doc in self.documents.values():

            print(doc)

        print("=" * 60)