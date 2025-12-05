from typing import Dict, Any
from memory_agent import MemoryAgent
from task_manager_agent import TaskManagerAgent
from planner_agent import PlannerAgent
from advisor_agent import AdvisorAgent


class Orchestrator:
    """
    Simple rule-based router that decides which agent to call.
    """

    def __init__(self):
        self.memory = MemoryAgent()
        self.task_manager = TaskManagerAgent(self.memory)
        self.planner = PlannerAgent(self.memory)
        self.advisor = AdvisorAgent(self.memory)

    def handle_user_message(self, text: str) -> Dict[str, Any]:
        lowered = text.lower().strip()

        if lowered.startswith("add task"):
            return self._handle_add_task(text)

        if lowered.startswith("list tasks"):
            return self._handle_list_tasks()

        if "plan my day" in lowered:
            return self._handle_plan_day(text)

        # default → advice
        return {
            "type": "advice",
            "advice": self.advisor.advise(text),
        }

    def _handle_add_task(self, text: str) -> Dict[str, Any]:
        raw_title = text[len("add task"):].strip()
        if not raw_title:
            raw_title = "Untitled task"

        task = self.task_manager.add_task(title=raw_title)
        return {
            "type": "task_added",
            "task": task,
            "message": f"Task added: {task['title']}",
        }

    def _handle_list_tasks(self) -> Dict[str, Any]:
        tasks = self.task_manager.list_tasks()
        return {
            "type": "tasks_list",
            "tasks": tasks,
        }

    def _handle_plan_day(self, text: str) -> Dict[str, Any]:
        plan = self.planner.plan_day(day="today", constraints=text)
        return {
            "type": "plan",
            "plan": plan,
        }
