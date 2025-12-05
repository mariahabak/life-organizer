from typing import Dict, Any
from memory_agent import MemoryAgent
from llm_client import chat


class PlannerAgent:
    """
    Creates a simple day plan based on tasks and goals.
    """

    def __init__(self, memory_agent: MemoryAgent):
        self.memory = memory_agent

    def plan_day(self, day: str = "today", constraints: str = "") -> str:
        tasks = self.memory.load_tasks()
        goals = self.memory.load_goals()

        system_prompt = (
            "You are a helpful life planning assistant. "
            "Given the user's tasks, goals, and preferences, create a realistic "
            "schedule for a single day with time blocks. Be specific but concise."
        )

        user_prompt = (
            f"Plan the day {day}.\n\n"
            f"Tasks:\n{tasks}\n\n"
            f"Goals:\n{goals}\n\n"
            f"Constraints / Preferences:\n{constraints}\n\n"
            "Return the plan as a numbered list of time blocks."
        )

        return chat(system_prompt, user_prompt)
