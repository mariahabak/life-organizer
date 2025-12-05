from typing import Dict, Any, List
from memory_agent import MemoryAgent


class TaskManagerAgent:
    """
    Manages tasks: add, list, delete, etc.
    """

    def __init__(self, memory_agent: MemoryAgent):
        self.memory = memory_agent

    def _load_tasks(self) -> List[Dict[str, Any]]:
        return self.memory.load_tasks()

    def _save_tasks(self, tasks: List[Dict[str, Any]]) -> None:
        self.memory.save_tasks(tasks)

    def add_task(self, title: str, due: str | None = None, category: str = "general") -> Dict[str, Any]:
        tasks = self._load_tasks()
        new_task = {
            "id": len(tasks) + 1,
            "title": title,
            "due": due,
            "category": category,
            "status": "pending",
        }
        tasks.append(new_task)
        self._save_tasks(tasks)
        return new_task

    def list_tasks(self) -> List[Dict[str, Any]]:
        return self._load_tasks()

    def delete_task(self, task_id: int) -> bool:
        tasks = self._load_tasks()
        new_tasks = [t for t in tasks if t["id"] != task_id]
        deleted = len(new_tasks) != len(tasks)
        self._save_tasks(new_tasks)
        return deleted
