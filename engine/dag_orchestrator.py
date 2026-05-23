import yaml
from engine.react_loop import AgentEngine
from vector_db.tool_registry import ToolRegistry

class DagOrchestrator:
    """
    Оркестратор для парсингу та виконання YAML пайплайнів (графів).
    Використовує топологічне сортування для визначення порядку виконання.
    """
    def __init__(self, agent_engine: AgentEngine, tool_registry: ToolRegistry):
        self.engine = agent_engine
        self.tool_registry = tool_registry

    def _topological_sort(self, nodes: list, edges: list) -> list:
        """
        Виконує топологічне сортування графа для визначення порядку виконання нод.
        Повертає список ID нод у правильному порядку.
        """
        in_degree = {node['id']: 0 for node in nodes}
        graph = {node['id']: [] for node in nodes}
        
        for edge in edges:
            src = edge.get('source')
            tgt = edge.get('target')
            if src in graph and tgt in in_degree:
                graph[src].append(tgt)
                in_degree[tgt] += 1
                
        # Знаходимо ноди без вхідних ребер (стартові)
        queue = [n_id for n_id, deg in in_degree.items() if deg == 0]
        sorted_nodes = []
        
        while queue:
            current = queue.pop(0)
            sorted_nodes.append(current)
            
            for neighbor in graph[current]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
                    
        if len(sorted_nodes) != len(nodes):
            raise ValueError("Граф містить цикли або некоректні зв'язки. Топологічне сортування неможливе.")
            
        return sorted_nodes

    async def execute_workflow(self, task_id: str, yaml_content: str):
        """
        Головний метод: парсить YAML і виконує ноди одна за одною.
        """
        try:
            print(f"🔄 Починаю розбір графа для задачі {task_id}...")
            # 1. Парсинг YAML
            workflow = yaml.safe_load(yaml_content)
            if not workflow or not isinstance(workflow, dict):
                raise ValueError("Некоректний YAML формат.")
                
            nodes = workflow.get('nodes', [])
            edges = workflow.get('edges', [])
            
            if not nodes:
                print(f"⚠️ Граф порожній.")
                return
                
            # Словник для швидкого доступу до даних ноди
            nodes_dict = {n['id']: n for n in nodes}
            
            # 2. Визначення порядку виконання
            execution_order = self._topological_sort(nodes, edges)
            print(f"📋 Порядок виконання графа: {' -> '.join(execution_order)}")
            
            # 3. Виконання кожної ноди по черзі
            for node_id in execution_order:
                node_data = nodes_dict[node_id]
                node_type = node_data.get('type', 'MAIN')
                instruction = node_data.get('instruction', '')
                tool_names = node_data.get('tools', [])
                
                print(f"▶️ Запуск ноди {node_id} (Тип: {node_type})")
                
                # Повідомляємо UI про початок виконання ноди
                self.engine._send_to_kafka(task_id, step_type="node_started", content={"node_id": node_id}, status="processing")
                
                # Витягуємо схеми інструментів
                schemas_list = []
                for t_name in tool_names:
                    schema = self.tool_registry.get_tool_schema(t_name)
                    if schema:
                        schemas_list.append(schema)
                    else:
                        print(f"⚠️ Схему для інструмента '{t_name}' не знайдено.")

                # Виконуємо ReAct цикл для цієї ноди
                result = await self.engine.run(
                    task_id=task_id,
                    prompt=instruction,
                    node_type=node_type,
                    tools=schemas_list
                )
                
                # Перевірка на помилки (наприклад, CRITIC завалив валідацію або внутрішня помилка)
                if result and (result.startswith("Error") or "LIMIT REACHED" in result.upper()):
                    print(f"❌ Зупинка графа: Нода {node_id} завершилась з помилкою.")
                    # Відправляємо сигнал в Kafka про фейл пайплайну
                    self.engine._send_to_kafka(task_id, "workflow_failed", f"Пайплайн зупинено на ноді {node_id}. Причина: {result}", status="failed")
                    return
                
                # Повідомляємо UI про успішне завершення ноди
                self.engine._send_to_kafka(task_id, step_type="node_finished", content={"node_id": node_id}, status="processing")
                    
            print(f"✅ Виконання графа для задачі {task_id} успішно завершено.")
            self.engine._send_to_kafka(task_id, "workflow_completed", "Всі ноди виконані успішно.", status="completed")
            
        except yaml.YAMLError as ye:
            print(f"❌ Помилка парсингу YAML: {ye}")
            self.engine._send_to_kafka(task_id, "error", f"YAML Parser Error: {ye}", status="failed")
        except Exception as e:
            print(f"❌ Критична помилка оркестрації графа: {e}")
            self.engine._send_to_kafka(task_id, "error", f"Orchestrator Error: {e}", status="failed")
