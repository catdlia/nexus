import json
import uuid
import os
from typing import List, Dict, Any, Optional
from tools.base_tool import BaseTool

class ToolRegistry:
    """
    Реєстр інструментів. Використовує Qdrant для семантичного пошуку підходящих інструментів
    з автоматичним переходом в In-Memory режим при недоступності Qdrant або в тестовому середовищі.
    """

    def __init__(self, host: str = None, port: int = None, force_in_memory: bool = False):
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.collection_name = "nexus_tools"
        self._embedding_model = None
        self._in_memory = force_in_memory
        self._memory_tools: Dict[str, Dict[str, Any]] = {}
        self.client = None

        if not self._in_memory:
            try:
                from qdrant_client import QdrantClient
                self.client = QdrantClient(host=q_host, port=q_port, timeout=2.0)
                self._ensure_collection()
            except Exception as e:
                print(f"⚠️ Qdrant unavailable ({e}). Falling back to In-Memory ToolRegistry.")
                self._in_memory = True

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            try:
                from fastembed import TextEmbedding
                self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
            except Exception as e:
                print(f"⚠️ FastEmbed unavailable: {e}. Fallback to keyword matching.")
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
            print(f"⚠️ Qdrant Collection check failed: {e}. Using in-memory fallback.")
            self._in_memory = True

    def register_tool(self, tool: BaseTool):
        """
        Реєструє інструмент у векторній базі або в локальній пам'яті.
        """
        payload = {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.parameters_schema,
            "openai_format": tool.to_openai_tool(),
            "schema": json.dumps(tool.to_openai_tool(), ensure_ascii=False)
        }
        # Always update memory cache
        self._memory_tools[tool.name] = payload

        if self._in_memory or not self.client:
            return

        try:
            from qdrant_client.http import models
            description_text = f"Tool Name: {tool.name}. Description: {tool.description}"
            if self.embedding_model:
                embeddings = list(self.embedding_model.embed([description_text]))
                vector = [float(x) for x in embeddings[0]]
            else:
                vector = [0.0] * 384

            tool_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, tool.name))

            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=tool_id,
                        vector=vector,
                        payload=payload
                    )
                ]
            )
        except Exception as e:
            print(f"⚠️ Warning: Qdrant upsert failed for tool {tool.name}: {e}. Stored in memory.")
            self._in_memory = True

    def find_tools_for_task(self, task_description: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Знаходить найбільш підходящі інструменти для конкретної задачі.
        """
        if not self._in_memory and self.client and self.embedding_model:
            try:
                embeddings = list(self.embedding_model.embed([task_description]))
                vector = [float(x) for x in embeddings[0]]

                results = self.client.search(
                    collection_name=self.collection_name,
                    query_vector=vector,
                    limit=top_k
                )
                if results:
                    return [res.payload for res in results]
            except Exception as e:
                print(f"⚠️ Vector search failed: {e}. Falling back to memory search.")

        # In-memory keyword-based matching fallback
        query_words = set(task_description.lower().split())
        scored_tools = []
        for name, data in self._memory_tools.items():
            desc_words = set(data.get("description", "").lower().split())
            name_words = set(name.lower().split("_"))
            overlap = len(query_words.intersection(desc_words.union(name_words)))
            scored_tools.append((overlap, data))

        scored_tools.sort(key=lambda x: x[0], reverse=True)
        return [tool for _, tool in scored_tools[:top_k]]

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """
        Шукає схему інструменту за його точною назвою.
        """
        if tool_name in self._memory_tools:
            return self._memory_tools[tool_name].get("openai_format")

        if not self._in_memory and self.client:
            try:
                from qdrant_client.http import models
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
                    return results[0].payload.get("openai_format")
            except Exception as e:
                print(f"⚠️ Scroll error for {tool_name}: {e}")

        return None

    def search_tools(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Шукає інструменти за описом і повертає OpenAI tool schemas."""
        tools_payload = self.find_tools_for_task(query, top_k=limit)
        results = []
        for payload in tools_payload:
            schema_str = payload.get("schema")
            if schema_str:
                try:
                    results.append(json.loads(schema_str))
                except Exception:
                    pass
            elif payload.get("openai_format"):
                results.append(payload.get("openai_format"))
        return results

    def get_tools_for_step(self, step_description: str, required_tools: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Повертає інструменти для кроку за принципом Least Privilege:
        - Якщо задано required_tools: повертає тільки ці інструменти.
        - Якщо не задано або містить '*': повертає семантично відібрані інструменти.
        """
        if required_tools and "*" not in required_tools:
            selected = []
            for tool_name in required_tools:
                schema = self.get_tool_schema(tool_name)
                if schema:
                    selected.append(schema)
                elif tool_name in self._memory_tools:
                    selected.append(self._memory_tools[tool_name].get("openai_format"))
            return selected

        return self.search_tools(step_description, limit=5)
