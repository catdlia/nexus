from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
import uuid

class QdrantMemory:
    """
    Клас для роботи з векторною базою даних Qdrant з використанням реальних ембедінгів.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "agent_memory"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        """Ледача ініціалізація моделі ембедінгів"""
        if self._embedding_model is None:
            print("⏳ Завантаження моделі ембедінгів (це займе кілька секунд)...")
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        """
        Перевіряє наявність колекції і створює її з правильним розміром вектора.
        """
        try:
            if not self.client.collection_exists(self.collection_name):
                # Розмір вектора для моделі all-MiniLM-L6-v2 - 384
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
                print(f"✅ Колекція {self.collection_name} створена.")
        except Exception as e:
            print(f"❌ Помилка при перевірці/створенні колекції: {e}")

    def save_text(self, text: str, metadata: dict = None):
        """
        Генерує реальний ембедінг і зберігає текст у Qdrant.
        """
        try:
            # Генеруємо реальний вектор
            embeddings = list(self.embedding_model.embed([text]))
            vector = [float(x) for x in embeddings[0]]
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={"text": text, **(metadata or {})}
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Помилка при збереженні в Qdrant: {e}")

    def search(self, query: str, limit: int = 3):
        """
        Пошук за реальним вектором запиту.
        """
        try:
            # Генеруємо вектор для запиту
            embeddings = list(self.embedding_model.embed([query]))
            vector = [float(x) for x in embeddings[0]]
            
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=limit
            )
            return [res.payload.get("text") for res in results]
        except Exception as e:
            print(f"❌ Помилка при пошуку в Qdrant: {e}")
            return []
