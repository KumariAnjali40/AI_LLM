from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams

client = QdrantClient(
    url="YOUR_CLUSTER_URL",
    api_key="YOUR_API_KEY"
)

client.create_collection(
    collection_name="documents",
    vectors_config=VectorParams(
        size=384,
        distance="Cosine"
    )
)