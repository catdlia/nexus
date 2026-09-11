import uuid
import os
from typing import List, Dict, Any, Optional

class QdrantMemory:
    """
    Клас для роботи з пам'яттю агента.
    Підтримує Qdrant з автоматичним In-Memory fallback у тестовому або автономному середовищі.
    """
    def __init__(self, host: str = None, port: int = None, force_in_memory: bool = False):
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.collection_name = "agent_memory"
        self._embedding_model = None
        self._in_memory = force_in_memory
        self._memory_store: List[Dict[str, Any]] = []
        self.client = None

        if not self._in_memory:
            try:
                from qdrant_client import QdrantClient
                self.client = QdrantClient(host=q_host, port=q_port, timeout=2.0)
                self._ensure_collection()
            except Exception as e:
                print(f"⚠️ Qdrant unavailable ({e}). Falling back to In-Memory QdrantMemory.")
                self._in_memory = True

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            try:
                from fastembed import TextEmbedding
                self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
            except Exception as e:
                print(f"⚠️ FastEmbed unavailable: {e}")
                self._embedding_model = None
        return self._embedding_model

    def _ensure_collection(self):
        if self._in_memory or not self.client:
            return
        try:
            from qdrant_client.models import VectorParams, Distance
            collections = [c.name for c in self.client.get_collections().collections]
            if self.collection_name not in collections:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                )
                print(f"✅ Collection {self.collection_name} initialized.")
        except Exception as e:
            print(f"⚠️ Qdrant Connection Error (Memory): {e}. Using in-memory fallback.")
            self._in_memory = True

    def save_node_result(self, task_id: str, node_id: str, content: str):
        """Зберігає результат виконання конкретної ноди."""
        record = {
            "id": str(uuid.uuid4()),
            "task_id": str(task_id),
            "node_id": str(node_id),
            "content": content,
            "type": "node_result"
        }
        self._memory_store.append(record)

        if self._in_memory or not self.client:
            return

        try:
            from qdrant_client.http import models
            if self.embedding_model:
                embeddings = list(self.embedding_model.embed([content]))
                vector = [float(x) for x in embeddings[0]]
            else:
                vector = [0.0] * 384
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=record["id"],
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
            print(f"⚠️ Qdrant save_node_result failed: {e}. Kept in memory store.")

    def get_task_context(self, task_id: str) -> str:
        """Збирає всі попередні результати по задачі у єдиний контекст."""
        # Check in-memory store first
        matches = [m for m in self._memory_store if m.get("task_id") == str(task_id) and m.get("type") == "node_result"]
        
        if not matches and not self._in_memory and self.client:
            try:
                from qdrant_client.http import models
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
                matches = [res.payload for res in results]
            except Exception as e:
                print(f"⚠️ Qdrant get_task_context failed: {e}")

        if not matches:
            return "Попередні кроки відсутні."
            
        context = "Контекст попередніх кроків виконання:\n"
        for res in matches:
            node = res.get("node_id")
            content = res.get("content")
            context += f"--- Результат ноди {node} ---\n{content}\n"
        
        return context

    def save_text(self, text: str, metadata: dict = None):
        """Збереження довільного тексту."""
        record = {
            "id": str(uuid.uuid4()),
            "text": text,
            "metadata": metadata or {},
            "type": "generic_text"
        }
        self._memory_store.append(record)

        if self._in_memory or not self.client:
            return

        try:
            from qdrant_client.http import models
            if self.embedding_model:
                embeddings = list(self.embedding_model.embed([text]))
                vector = [float(x) for x in embeddings[0]]
            else:
                vector = [0.0] * 384
            self.client.upsert(
                collection_name=self.collection_name,
                points=[models.PointStruct(id=record["id"], vector=vector, payload={"text": text, **(metadata or {})})]
            )
        except Exception as e:
            print(f"⚠️ Qdrant Memory Error: {e}")
