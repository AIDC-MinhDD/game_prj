import os
import uuid
from dotenv import load_dotenv
from pymongo import MongoClient
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
from sentence_transformers import SentenceTransformer

load_dotenv()

# =====================
# Config
# =====================
MONGO_URI = os.getenv("MONGO_URI")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

BATCH_SIZE = 64
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# =====================
# Chunking
# =====================
def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100):
    """
    Character-based chunking with overlap
    """
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())
        start += chunk_size - overlap

    return chunks

# =====================
# Mongo
# =====================
mongo = MongoClient(MONGO_URI)
mongo_collection = mongo["game"]["test"]

# =====================
# Embedding model
# =====================
model = SentenceTransformer(EMBEDDING_MODEL)

# =====================
# Qdrant
# =====================
qdrant = QdrantClient(url=QDRANT_URL)

if not qdrant.collection_exists(QDRANT_COLLECTION):
    qdrant.create_collection(
        collection_name=QDRANT_COLLECTION,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

# =====================
# Ingest with Chunking
# =====================
points_batch = []
total = 0

for doc in mongo_collection.find():
    full_text = f"""
    Game name: {doc.get('name', '')}
    Description: {doc.get('short_description', '')}
    Genres: {', '.join(doc.get('genres', []))}
    Tags: {', '.join(doc.get('tags', []))}
    """.strip()

    chunks = chunk_text(
        full_text,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    for idx, chunk in enumerate(chunks):
        vector = model.encode(chunk).tolist()

        # UUID ổn định cho từng chunk
        point_id = uuid.uuid5(
            uuid.NAMESPACE_DNS,
            f"{doc['_id']}_chunk_{idx}"
        )

        points_batch.append(
            PointStruct(
                id=str(point_id),
                vector=vector,
                payload={
                    "content": chunk,
                    "appid": doc.get("appid"),
                    "name": doc.get("name"),
                    "genres": doc.get("genres"),
                    "tags": doc.get("tags"),
                    "chunk_index": idx,
                    "total_chunks": len(chunks),
                    "source": "game"
                }
            )
        )

        if len(points_batch) >= BATCH_SIZE:
            qdrant.upsert(
                collection_name=QDRANT_COLLECTION,
                points=points_batch
            )
            total += len(points_batch)
            print(f"Upserted {total} chunks")
            points_batch = []

# =====================
# Flush remaining
# =====================
if points_batch:
    qdrant.upsert(
        collection_name=QDRANT_COLLECTION,
        points=points_batch
    )
    total += len(points_batch)

print(f"✅ DONE. Total chunks upserted: {total}")
