import json
import uuid
import os
from typing import List, Dict, Any, Optional
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.models import VectorParams, Distance
from fastembed import TextEmbedding
from tools.base_tool import BaseTool


class ToolRegistry:
    """
    Реєстр інструментів, що використовує Qdrant для семантичного пошуку підходящих інструментів для задачі.
    """

    def __init__(self, host: str = None, port: int = None):
        # Use env vars if not provided, fallback to defaults
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.client = QdrantClient(host=q_host, port=q_port)
        self.collection_name = "nexus_tools"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            # Using fastembed for performance in the hackathon
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            collections = [c.name for c in self.client.get_collections().collections]
            if self.collection_name not in collections:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    # all-MiniLM-L6-v2 has size 384
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                )
                print(f"✅ Collection {self.collection_name} initialized.")
        except Exception as e:
            print(f"❌ Qdrant Connection Error: {e}")

    def register_tool(self, tool: BaseTool):
        """
        Реєструє інструмент у векторній базі даних.
        """
        try:
            description_text = f"Tool Name: {tool.name}. Description: {tool.description}"
            embeddings = list(self.embedding_model.embed([description_text]))
            vector = [float(x) for x in embeddings[0]]

            schema_json = json.dumps(tool.to_openai_tool(), ensure_ascii=False)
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
                            "parameters": tool.parameters_schema,
                            "openai_format": tool.to_openai_tool(),
                            "schema": schema_json
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Error registering tool {tool.name}: {e}")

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
            print(f"❌ Error searching tools: {e}")
            return []

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """
        Шукає схему інструменту за його точною назвою.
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
                return results[0].payload.get("openai_format")
            return None
        except Exception as e:
            print(f"❌ Error getting tool schema {tool_name}: {e}")
            return None

    def search_tools(self, query: str, limit: int = 5):
        """Шукає інструменти за описом"""
        try:
            embeddings = list(self.embedding_model.embed([query]))
            vector = [float(x) for x in embeddings[0]]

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
            print(f"❌ Error searching tools for query '{query}': {e}")
            return []
