# from qdrant_client import QdrantClient
# from qdrant_client.models import (
#     VectorParams,
#     Distance,
#     PointStruct,
# )
# from sentence_transformers import SentenceTransformer

# # ==============================
# # Qdrant Configuration
# # ==============================

# QDRANT_URL = "https://07c6bb3b-95ee-4342-9c01-8ddf906a9c1f.us-east-1-1.aws.cloud.qdrant.io"
# QDRANT_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6NDEyY2RmODMtZmJlNS00YjAyLTgxOTktNWY0OTBlMDhkZDdkIn0.8goKHLSLK437DvzOP8traOdekM3KOEC7m4P5xwQ2L9A"
# COLLECTION_NAME = "visual_doc"

# # ==============================
# # Connect to Qdrant
# # ==============================

# client = QdrantClient(
#     url=QDRANT_URL,
#     api_key=QDRANT_API_KEY
# )

# # ==============================
# # Load Embedding Model
# # ==============================

# model = SentenceTransformer("all-MiniLM-L6-v2")

# VECTOR_SIZE = 384

# # ==============================
# # Create Collection (if not exists)
# # ==============================

# collections = client.get_collections().collections
# collection_names = [c.name for c in collections]

# if COLLECTION_NAME not in collection_names:
#     client.create_collection(
#         collection_name=COLLECTION_NAME,
#         vectors_config=VectorParams(
#             size=VECTOR_SIZE,
#             distance=Distance.COSINE
#         )
#     )
#     print("Collection created.")
# else:
#     print("Collection already exists.")

# # ==============================
# # Sample Documents
# # ==============================

# documents = [
#     # ================= DOGS =================
#     ("I love dogs", "dogs"),
#     ("Dogs are loyal animals", "dogs"),
#     ("Puppies are adorable", "dogs"),
#     ("Golden retrievers are friendly", "dogs"),
#     ("Dogs bark loudly", "dogs"),
#     ("Pet dogs need care", "dogs"),
#     ("Dogs enjoy playing outside", "dogs"),
#     ("Dogs like to run", "dogs"),
#     ("Some dogs guard houses", "dogs"),
#     ("Dogs can learn tricks", "dogs"),
#     ("Labrador dogs are popular", "dogs"),
#     ("Dogs need regular exercise", "dogs"),
#     ("Many families own dogs", "dogs"),
#     ("Dogs wag their tails", "dogs"),
#     ("Dogs love their owners", "dogs"),
#     ("Puppies need training", "dogs"),
#     ("Dogs are cute animals", "dogs"),
#     ("Dogs can swim", "dogs"),
#     ("German shepherds are intelligent", "dogs"),
#     ("Dogs make great companions", "dogs"),

#     # ================= CATS =================
#     ("Cats are wonderful pets", "cats"),
#     ("Cats sleep all day", "cats"),
#     ("Persian cats are beautiful", "cats"),
#     ("Cats like milk", "cats"),
#     ("Kittens are playful", "cats"),
#     ("Cats climb trees", "cats"),
#     ("Cats have sharp claws", "cats"),
#     ("Many people love cats", "cats"),
#     ("Cats enjoy sleeping", "cats"),
#     ("Cats chase mice", "cats"),
#     ("Cats can jump high", "cats"),
#     ("Cats have soft fur", "cats"),
#     ("Cats purr softly", "cats"),
#     ("Cats are independent animals", "cats"),
#     ("Black cats are popular pets", "cats"),
#     ("Cats enjoy sunny places", "cats"),
#     ("Cats clean themselves", "cats"),
#     ("Kittens grow quickly", "cats"),
#     ("Cats like warm places", "cats"),
#     ("Cats are curious animals", "cats"),

#     # ================= AI =================
#     ("Machine learning is amazing", "ai"),
#     ("Artificial intelligence is changing the world", "ai"),
#     ("Neural networks learn patterns", "ai"),
#     ("Deep learning uses large models", "ai"),
#     ("Transformers power modern AI", "ai"),
#     ("Large language models generate text", "ai"),
#     ("AI helps automate tasks", "ai"),
#     ("Computer vision analyzes images", "ai"),
#     ("Natural language processing understands text", "ai"),
#     ("AI models require training", "ai"),
#     ("Embeddings represent semantic meaning", "ai"),
#     ("Vector databases store embeddings", "ai"),
#     ("LLMs answer questions", "ai"),
#     ("Generative AI creates content", "ai"),
#     ("AI agents perform tasks", "ai"),
#     ("Machine learning uses data", "ai"),
#     ("Deep neural networks solve problems", "ai"),
#     ("AI systems improve efficiency", "ai"),
#     ("Transformers use attention mechanisms", "ai"),
#     ("Language models predict tokens", "ai"),

#     # ================= PROGRAMMING =================
#     ("Python is a programming language", "programming"),
#     ("Java is widely used", "programming"),
#     ("Algorithms solve problems", "programming"),
#     ("Data structures improve efficiency", "programming"),
#     ("Software engineering builds systems", "programming"),
#     ("Functions make code reusable", "programming"),
#     ("Programming requires practice", "programming"),
#     ("Object oriented programming is popular", "programming"),
#     ("Debugging finds software bugs", "programming"),
#     ("APIs connect applications", "programming"),
#     ("Databases store information", "programming"),
#     ("React builds user interfaces", "programming"),
#     ("FastAPI develops APIs", "programming"),
#     ("Git tracks code changes", "programming"),
#     ("Developers write source code", "programming"),
#     ("Python supports machine learning", "programming"),
#     ("Backend systems process requests", "programming"),
#     ("Frontend applications run in browsers", "programming"),
#     ("Programming improves problem solving", "programming"),
#     ("Code should be maintainable", "programming"),

#     # ================= SPORTS =================
#     ("Cricket is popular in India", "sports"),
#     ("Football is played worldwide", "sports"),
#     ("Virat Kohli is a cricketer", "sports"),
#     ("Teams compete in tournaments", "sports"),
#     ("Players train every day", "sports"),
#     ("Sports improve fitness", "sports"),
#     ("The match was exciting", "sports"),
#     ("Athletes practice regularly", "sports"),
#     ("Basketball is a team sport", "sports"),
#     ("Olympic games occur every four years", "sports"),
#     ("Fans watch sporting events", "sports"),
#     ("Football players score goals", "sports"),
#     ("Cricket matches can last several days", "sports"),
#     ("Sports require discipline", "sports"),
#     ("Running improves endurance", "sports"),
#     ("Swimming is good exercise", "sports"),
#     ("Tennis is played with rackets", "sports"),
#     ("Coaches train athletes", "sports"),
#     ("Stadiums host sports events", "sports"),
#     ("Sports build teamwork", "sports"),
# ]

# # ==============================
# # Convert Documents to Vectors
# # ==============================

# points = []

# for idx, text in enumerate(documents):
#     embedding = model.encode(text).tolist()

#     points.append(
#         PointStruct(
#             id=idx + 1,
#             vector=embedding,
#             payload={
#                 "text": text
#             }
#         )
#     )

# # ==============================
# # Upload to Qdrant
# # ==============================

# client.upsert(
#     collection_name=COLLECTION_NAME,
#     points=points
# )

# print("Documents uploaded successfully!")

# # ==============================
# # Search Example
# # ==============================

# query = "Tell me about AI"

# query_vector = model.encode(query).tolist()

# results = client.query_points(
#     collection_name=COLLECTION_NAME,
#     query=query_vector,
#     limit=3
# )

# print("\nSearch Results:\n")

# for result in results.points:
#     print("-----------------------------------")
#     print("Score :", result.score)
#     print("Text  :", result.payload["text"])


from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct,
)
from sentence_transformers import SentenceTransformer

# ==========================================
# QDRANT CONFIGURATION
# ==========================================

QDRANT_URL = "https://07c6bb3b-95ee-4342-9c01-8ddf906a9c1f.us-east-1-1.aws.cloud.qdrant.io"
QDRANT_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6NDEyY2RmODMtZmJlNS00YjAyLTgxOTktNWY0OTBlMDhkZDdkIn0.8goKHLSLK437DvzOP8traOdekM3KOEC7m4P5xwQ2L9A"

COLLECTION_NAME = "visual_doc"

# ==========================================
# CONNECT TO QDRANT
# ==========================================

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
)

# ==========================================
# DELETE OLD COLLECTION (Optional)
# ==========================================

# collections = [c.name for c in client.get_collections().collections]

# if COLLECTION_NAME in collections:
#     client.delete_collection(COLLECTION_NAME)
#     print("Old collection deleted.")

# # ==========================================
# # LOAD EMBEDDING MODEL
# # ==========================================

# model = SentenceTransformer("all-MiniLM-L6-v2")

# VECTOR_SIZE = 384

# # ==========================================
# # CREATE COLLECTION
# # ==========================================

# client.create_collection(
#     collection_name=COLLECTION_NAME,
#     vectors_config=VectorParams(
#         size=VECTOR_SIZE,
#         distance=Distance.COSINE
#     )
# )

# print("Collection created.")

# # ==========================================
# # DOCUMENTS
# # ==========================================

# documents = [
#     # DOGS
#     ("I love dogs", "dogs"),
#     ("Dogs are loyal animals", "dogs"),
#     ("Puppies are adorable", "dogs"),
#     ("Golden retrievers are friendly", "dogs"),
#     ("Dogs bark loudly", "dogs"),
#     ("Pet dogs need care", "dogs"),
#     ("Dogs enjoy playing outside", "dogs"),
#     ("Dogs like to run", "dogs"),
#     ("Some dogs guard houses", "dogs"),
#     ("Dogs can learn tricks", "dogs"),
#     ("Labrador dogs are popular", "dogs"),
#     ("Dogs need regular exercise", "dogs"),
#     ("Many families own dogs", "dogs"),
#     ("Dogs wag their tails", "dogs"),
#     ("Dogs love their owners", "dogs"),
#     ("Puppies need training", "dogs"),
#     ("Dogs are cute animals", "dogs"),
#     ("Dogs can swim", "dogs"),
#     ("German shepherds are intelligent", "dogs"),
#     ("Dogs make great companions", "dogs"),

#     # CATS
#     ("Cats are wonderful pets", "cats"),
#     ("Cats sleep all day", "cats"),
#     ("Persian cats are beautiful", "cats"),
#     ("Cats like milk", "cats"),
#     ("Kittens are playful", "cats"),
#     ("Cats climb trees", "cats"),
#     ("Cats have sharp claws", "cats"),
#     ("Many people love cats", "cats"),
#     ("Cats enjoy sleeping", "cats"),
#     ("Cats chase mice", "cats"),
#     ("Cats can jump high", "cats"),
#     ("Cats have soft fur", "cats"),
#     ("Cats purr softly", "cats"),
#     ("Cats are independent animals", "cats"),
#     ("Black cats are popular pets", "cats"),
#     ("Cats enjoy sunny places", "cats"),
#     ("Cats clean themselves", "cats"),
#     ("Kittens grow quickly", "cats"),
#     ("Cats like warm places", "cats"),
#     ("Cats are curious animals", "cats"),

#     # AI
#     ("Machine learning is amazing", "ai"),
#     ("Artificial intelligence is changing the world", "ai"),
#     ("Neural networks learn patterns", "ai"),
#     ("Deep learning uses large models", "ai"),
#     ("Transformers power modern AI", "ai"),
#     ("Large language models generate text", "ai"),
#     ("AI helps automate tasks", "ai"),
#     ("Computer vision analyzes images", "ai"),
#     ("Natural language processing understands text", "ai"),
#     ("AI models require training", "ai"),
#     ("Embeddings represent semantic meaning", "ai"),
#     ("Vector databases store embeddings", "ai"),
#     ("LLMs answer questions", "ai"),
#     ("Generative AI creates content", "ai"),
#     ("AI agents perform tasks", "ai"),
#     ("Machine learning uses data", "ai"),
#     ("Deep neural networks solve problems", "ai"),
#     ("AI systems improve efficiency", "ai"),
#     ("Transformers use attention mechanisms", "ai"),
#     ("Language models predict tokens", "ai"),

#     # PROGRAMMING
#     ("Python is a programming language", "programming"),
#     ("Java is widely used", "programming"),
#     ("Algorithms solve problems", "programming"),
#     ("Data structures improve efficiency", "programming"),
#     ("Software engineering builds systems", "programming"),
#     ("Functions make code reusable", "programming"),
#     ("Programming requires practice", "programming"),
#     ("Object oriented programming is popular", "programming"),
#     ("Debugging finds software bugs", "programming"),
#     ("APIs connect applications", "programming"),
#     ("Databases store information", "programming"),
#     ("React builds user interfaces", "programming"),
#     ("FastAPI develops APIs", "programming"),
#     ("Git tracks code changes", "programming"),
#     ("Developers write source code", "programming"),
#     ("Python supports machine learning", "programming"),
#     ("Backend systems process requests", "programming"),
#     ("Frontend applications run in browsers", "programming"),
#     ("Programming improves problem solving", "programming"),
#     ("Code should be maintainable", "programming"),

#     # SPORTS
#     ("Cricket is popular in India", "sports"),
#     ("Football is played worldwide", "sports"),
#     ("Virat Kohli is a cricketer", "sports"),
#     ("Teams compete in tournaments", "sports"),
#     ("Players train every day", "sports"),
#     ("Sports improve fitness", "sports"),
#     ("The match was exciting", "sports"),
#     ("Athletes practice regularly", "sports"),
#     ("Basketball is a team sport", "sports"),
#     ("Olympic games occur every four years", "sports"),
#     ("Fans watch sporting events", "sports"),
#     ("Football players score goals", "sports"),
#     ("Cricket matches can last several days", "sports"),
#     ("Sports require discipline", "sports"),
#     ("Running improves endurance", "sports"),
#     ("Swimming is good exercise", "sports"),
#     ("Tennis is played with rackets", "sports"),
#     ("Coaches train athletes", "sports"),
#     ("Stadiums host sports events", "sports"),
#     ("Sports build teamwork", "sports"),
# ]

# # ==========================================
# # CREATE EMBEDDINGS
# # ==========================================

# texts = [doc[0] for doc in documents]

# embeddings = model.encode(texts)

# print("Embedding shape:", embeddings.shape)

# # ==========================================
# # CREATE POINTS
# # ==========================================

# points = []

# for idx, ((text, category), embedding) in enumerate(
#     zip(documents, embeddings)
# ):
#     points.append(
#         PointStruct(
#             id=idx + 1,
#             vector=embedding.tolist(),
#             payload={
#                 "text": text,
#                 "category": category,
#             }
#         )
#     )

# # ==========================================
# # UPLOAD TO QDRANT
# # ==========================================

# client.upsert(
#     collection_name=COLLECTION_NAME,
#     points=points
# )

# print("Documents uploaded successfully!")

# # ==========================================
# # SEARCH EXAMPLE
# # ==========================================

# query = "Tell me about artificial intelligence"

# query_vector = model.encode(query).tolist()

# results = client.query_points(
#     collection_name=COLLECTION_NAME,
#     query=query_vector,
#     limit=5,
# )

# print("\nSearch Results:\n")

# for result in results.points:
#     print("--------------------------------")
#     print("Score:", result.score)
#     print("Category:", result.payload["category"])
#     print("Text:", result.payload["text"])
    
    
    
count = client.count(
    collection_name=COLLECTION_NAME,
    exact=True
)

print(count)