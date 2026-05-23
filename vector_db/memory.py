from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.models import VectorParams, Distance
from fastembed import TextEmbedding
import uuid
import os
from typing import List, Dict, Any

class QdrantMemory:
    """
    Клас для роботи з векторною базу даних Qdrant. 
    Тепер підтримує збереження та отримання контексту задачі.
    """
    def __init__(self, host: str = None, port: int = None):
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.client = QdrantClient(host=q_host, port=q_port)
        self.collection_name = "agent_memory"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            collections = [c.name for c in self.client.get_collections().collections]
            if self.collection_name not in collections:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                )
                print(f"✅ Collection {self.collection_name} initialized.")
        except Exception as e:
            print(f"❌ Qdrant Connection Error (Memory): {e}")

    def save_node_result(self, task_id: str, node_id: str, content: str):
        """Зберігає результат виконання конкретної ноди."""
        try:
            embeddings = list(self.embedding_model.embed([content]))
            vector = [float(x) for x in embeddings[0]]
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={
                            "task_id": task_id,
                            "node_id": node_id,
                            "content": content,
                            "type": "node_result"
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Error saving node result: {e}")

    def get_task_context(self, task_id: str) -> str:
        """Збирає всі попередні результати по задачі у єдиний контекст."""
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(key="task_id", match=models.MatchValue(value=task_id)),
                        models.FieldCondition(key="type", match=models.MatchValue(value="node_result"))
                    ]
                ),
                limit=100
            )
            
            if not results:
                return "Попередні кроки відсутні."
                
            context = "Контекст попередніх кроків виконання:\n"
            for res in results:
                node = res.payload.get("node_id")
                content = res.payload.get("content")
                context += f"--- Результат ноди {node} ---\n{content}\n"
            
            return context
        except Exception as e:
            print(f"❌ Error getting task context: {e}")
            return "Не вдалося отримати контекст."

    def save_text(self, text: str, metadata: dict = None):
        """Збереження довільного тексту."""
        try:
            embeddings = list(self.embedding_model.embed([text]))
            vector = [float(x) for x in embeddings[0]]
            self.client.upsert(
                collection_name=self.collection_name,
                points=[models.PointStruct(id=str(uuid.uuid4()), vector=vector, payload={"text": text, **(metadata or {})})]
            )
        except Exception as e:
            print(f"❌ Qdrant Memory Error: {e}")
