from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
import uuid
from typing import List, Dict, Any

class QdrantMemory:
    """
    Клас для роботи з векторною базою даних Qdrant. 
    Тепер підтримує збереження та отримання контексту задачі.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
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
            if not self.client.collection_exists(self.collection_name):
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
        except Exception as e:
            print(f"Помилка Qdrant: {e}")

    def save_node_result(self, task_id: str, node_id: str, content: str):
        """Зберігає результат виконання конкретної ноди."""
        try:
            # Генеруємо ембедінг для семантичного пошуку в майбутньому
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
            print(f"Помилка збереження результату ноди: {e}")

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
            print(f"Помилка отримання контексту: {e}")
            return "Не вдалося отримати контекст."

    def save_text(self, text: str, metadata: dict = None):
        """Збереження довільного тексту (стара реалізація для сумісності)."""
        try:
            embeddings = list(self.embedding_model.embed([text]))
            vector = [float(x) for x in embeddings[0]]
            self.client.upsert(
                collection_name=self.collection_name,
                points=[models.PointStruct(id=str(uuid.uuid4()), vector=vector, payload={"text": text, **(metadata or {})})]
            )
        except Exception as e:
            print(f"Помилка Qdrant: {e}")
