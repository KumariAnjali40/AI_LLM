from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaEmbeddings

pdf_path = Path(__file__).parent / "test_document.pdf"

# load this file in python program

loader = PyPDFLoader(file_path = pdf_path)

docs = loader.load()

text_splitters = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 400
)

chunks = text_splitters.split_documents(documents = docs)

# print(docs[0])

# vector embedding for the chunk

# emmbedding_model = OpenAIEmbeddings(
#     model = "text-embedding-3-large"
# )

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = QdrantVectorStore.from_documents(
    documents = chunks,
    embedding = embedding_model,
    url = "http://localhost:6333",
    collection_name = "learning_rag"
)

print("Indexing of documents is done")

