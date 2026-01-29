import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient

load_dotenv()


class Retriever:
    def __init__(self):
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL")
        )
        self.collection = os.getenv("QDRANT_COLLECTION")

    def _extract_content(self, item):
        """
        Handle all possible return types from qdrant-client 1.16.x
        """
        # Case 1: ScoredPoint
        if hasattr(item, "payload"):
            return item.payload.get("content")

        # Case 2: tuple (legacy)
        if isinstance(item, tuple):
            sp = item[0]
            if hasattr(sp, "payload"):
                return sp.payload.get("content")

        return None

    def search(self, vector, top_k: int):
        response = self.client.query_points(
            collection_name=self.collection,
            query=vector,
            limit=top_k,
            with_payload=True
        )

        points = response.points

        contents = []
        for point in points:
            payload = point.payload or {}
            content = payload.get("content")
            if content:
                contents.append({
                "content": content,
                "score": float(point.score)
            })

        return contents
