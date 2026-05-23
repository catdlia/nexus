from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
from tools.base_tool import BaseTool
import uuid
from typing import List, Dict, Any, Optional

class ToolRegistry:
    """
    Реєстр інструментів, що використовує Qdrant для семантичного пошуку підходящих інструментів для задачі.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "tool_registry"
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
            print(f"❌ Помилка при створенні колекції реєстру: {e}")

    def register_tool(self, tool: BaseTool):
        """
        Реєструє інструмент у векторній базі даних.
        """
        try:
            description_text = f"Tool Name: {tool.name}. Description: {tool.description}"
            embeddings = list(self.embedding_model.embed([description_text]))
            vector = [float(x) for x in embeddings[0]]

            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={
                            "name": tool.name,
                            "description": tool.description,
                            "parameters": tool.parameters_schema,
                            "openai_format": tool.to_openai_tool()
                        }
                    )
                ]
            )
            print(f"🛠️ Інструмент '{tool.name}' зареєстровано.")
        except Exception as e:
            print(f"❌ Помилка при реєстрації інструменту: {e}")

    def find_tools_for_task(self, task_description: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Знаходить найбільш підходящі інструменти для конкретної задачі.
        """
        try:
            embeddings = list(self.embedding_model.embed([task_description]))
            vector = [float(x) for x in embeddings[0]]

            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=top_k
            )
            return [res.payload for res in results]
        except Exception as e:
            print(f"❌ Помилка при пошуку інструментів: {e}")
            return []

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """
        Шукає схему інструменту за його точною назвою.
        Повертає формат, готовий для OpenAI/Groq API.
        """
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="name", 
                            match=models.MatchValue(value=tool_name)
                        )
                    ]
                ),
                limit=1
            )
            
            if results:
                # Повертаємо підготовлений openai_format (з type: function)
                return results[0].payload.get("openai_format")
            return None
        except Exception as e:
            print(f"❌ Помилка при отриманні схеми інструменту {tool_name}: {e}")
            return None
