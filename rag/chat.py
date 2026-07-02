

# from langchain_qdrant import QdrantVectorStore
# from langchain_ollama import OllamaEmbeddings, ChatOllama
# from openai import OpenAI


# client = OpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="ollama"
# )

# embedding_model = OllamaEmbeddings(
#     model="nomic-embed-text"
# )


# vector_db = QdrantVectorStore.from_existing_collection(
#     embedding = embedding_model,
#     url = "http://localhost:6333",
#     collection_name = "learning_rag"
# )

# # take user imput

# user = input(" Ask something")

# search_result = vector_db.similarity_search(query= user_query)

# context = "\n\n\n".join([f"Page Content: {result.page_content}\n Page Number: {result.metadata['page_label']}\n File Location: {result.metadata['source']}" for result in search_result])

# SYSTEM_PROMPT = f"""
#  you are a helpful ai assistant who answer user query based on the available context retrived from a pdf file along with page content and page naumber.
#  you should only answer the user question based on the following context and navigate the user to open the right page number to know more.
 
#  Context: {context}
# """


# response = client.chat.completions.create(
#     # model = "gpt-40",
#     model="qwen3",
#     messages= [
#         {"role": "system", "content": SYSTEM_PROMPT}, 
#         {"role": "user", "content": user_query}
#     ]
# )

# print(f"this is output {response.choices[0].message.content}")

from langchain_qdrant import QdrantVectorStore
from langchain_ollama import OllamaEmbeddings
from openai import OpenAI

client = OpenAI(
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

user_query = input("Ask something: ")

search_results = vector_db.similarity_search(
    query=user_query,
    k=3
)

context = "\n\n".join(
    [
        f"""
Page Content: {doc.page_content}

Page Number: {doc.metadata.get('page_label')}

File Location: {doc.metadata.get('source')}
"""
        for doc in search_results
    ]
)

# SYSTEM_PROMPT = f"""
# You are a helpful AI assistant.

# Answer only from the provided context.

# If the answer is not present in the context, say:
# "I could not find that information in the document."

# Context:
# {context}
# """

SYSTEM_PROMPT = f"""
You are a helpful AI assistant.

Answer only from the provided context.

For every answer:
1. Mention the page number(s) used.
2. If information comes from multiple pages, list all page numbers.
3. At the end of the answer add:

Sources:
- Page X
- Page Y

If the answer is not present in the context, say:
"I could not find that information in the document."

Context:
{context}
"""

response = client.chat.completions.create(
    model="qwen3",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]
)

print(response.choices[0].message.content)