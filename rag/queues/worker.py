from openai import OpenAI

from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaEmbeddings


openai_client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)


def process_query(query: str):

    search_results = vector_db.similarity_search(
        query=query,
        k=3
    )

    context = "\n\n".join(
        [doc.page_content for doc in search_results]
    )

    SYSTEM_PROMPT = f"""
You are a helpful AI assistant.

Answer only from the provided context.

For every answer:
1. Mention the page number(s) used.
2. If information comes from multiple pages, list all page numbers.
3. At the end add:

Sources:
- Page X
- Page Y

If the answer is not present in the context, say:
"I could not find that information in the document."

Context:
{context}
"""

    response = openai_client.chat.completions.create(
        model="qwen3",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
    )

    answer = response.choices[0].message.content

    print(answer)

    return answer


user_query = input("Ask something: ")
process_query(user_query)