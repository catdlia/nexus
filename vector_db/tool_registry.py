import json
import uuid
from qdrant_client import QdrantClient
from qdrant_client.http import models
from fastembed import TextEmbedding
from tools.base_tool import BaseTool


class ToolRegistry:
    """
    Реєстр інструментів (Скілів) для Головного Оркестратора.
    Шукає релевантні інструменти за допомогою семантичного пошуку.
    """

    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "agent_tools"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        """Ледача ініціалізація моделі, щоб не гальмувати старт сервера"""
        if self._embedding_model is None:
            print("⏳ Завантаження моделі ембедінгів для інструментів...")
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        """Створює колекцію для інструментів, якщо її немає"""
        try:
            if not self.client.collection_exists(self.collection_name):
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
                print(f"✅ Колекція {self.collection_name} успішно створена.")
        except Exception as e:
            print(f"❌ Помилка створення колекції інструментів: {e}")

    def register_tool(self, tool: BaseTool):
        """Реєструє інструмент у векторній базі"""
        try:
            # Робимо ембедінг опису інструменту
            embeddings = list(self.embedding_model.embed([tool.description]))
            vector = [float(x) for x in embeddings[0]]

            # Зберігаємо схему як JSON, щоб легко віддавати її по API
            schema_json = json.dumps(tool.to_openai_tool(), ensure_ascii=False)

            # Використовуємо детермінований UUID на основі імені, щоб не дублювати інструменти при рестарті
            tool_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, tool.name))

            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=tool_id,
                        vector=vector,
                        payload={
                            "name": tool.name,
                            "description": tool.description,
                            "schema": schema_json
                        }
                    )
                ]
            )
            print(f"✅ Інструмент '{tool.name}' зареєстровано в Qdrant.")
        except Exception as e:
            print(f"❌ Помилка реєстрації інструмента {tool.name}: {e}")

    def search_tools(self, query: str, limit: int = 5):
        """Шукає інструменти за описом"""
        try:
            # Робимо ембедінг пошукового запиту
            embeddings = list(self.embedding_model.embed([query]))
            vector = [float(x) for x in embeddings[0]]

            # Шукаємо у Qdrant
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=limit
            )

            found_tools = []
            for res in results:
                schema_str = res.payload.get("schema")
                if schema_str:
                    found_tools.append(json.loads(schema_str))

            return found_tools
        except Exception as e:
            print(f"❌ Помилка пошуку інструментів для запиту '{query}': {e}")
            return []