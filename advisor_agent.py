from memory_agent import MemoryAgent
from llm_client import chat


class AdvisorAgent:
    """
    Gives friendly advice based on tasks, goals and preferences.
    """

    def __init__(self, memory_agent: MemoryAgent):
        self.memory = memory_agent

    def advise(self, question: str) -> str:
        tasks = self.memory.load_tasks()
        goals = self.memory.load_goals()
        prefs = self.memory.load_prefs()

        system_prompt = (
            "You are a supportive life coach and study advisor. "
            "Give practical, kind, and realistic advice. Keep answers short and clear."
        )

        user_prompt = (
            f"User question: {question}\n\n"
            f"Known tasks: {tasks}\n\n"
            f"Known goals: {goals}\n\n"
            f"Preferences: {prefs}\n\n"
            "Give advice tailored to this situation."
        )

        return chat(system_prompt, user_prompt)
