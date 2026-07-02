from database.document import Document
from database.vector_db import VectorDB

db = VectorDB()


doc1 = Document(
    id=1,
    text="Python is a programming language.",
    vector=[0.12, 0.45, 0.82],
    metadata={"category": "Programming"},
)

doc2 = Document(
    id=2,
    text="Employees receive 20 paid leave days.",
    vector=[-0.31, 0.91, 0.18],
    metadata={"category": "HR"},
)

doc3 = Document(
    id=3,
    text="Apple released the iPhone 15.",
    vector=[0.83, -0.22, 0.44],
    metadata={"category": "Technology"},
)


db.insert(doc1)
db.insert(doc2)
db.insert(doc3)

db.display()