import json
import os
from typing import List, Dict, Any
from config import TASKS_FILE, PREFS_FILE, GOALS_FILE


def _safe_load(path: str, default):
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return default


def _safe_save(path: str, data) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


class MemoryAgent:
    """
    Handles reading/writing tasks, preferences, and goals from JSON files.
    """

    def load_tasks(self) -> List[Dict[str, Any]]:
        return _safe_load(TASKS_FILE, [])

    def save_tasks(self, tasks: List[Dict[str, Any]]) -> None:
        _safe_save(TASKS_FILE, tasks)

    def load_prefs(self) -> Dict[str, Any]:
        return _safe_load(PREFS_FILE, {})

    def save_prefs(self, prefs: Dict[str, Any]) -> None:
        _safe_save(PREFS_FILE, prefs)

    def load_goals(self) -> List[Dict[str, Any]]:
        return _safe_load(GOALS_FILE, [])

    def save_goals(self, goals: List[Dict[str, Any]]) -> None:
        _safe_save(GOALS_FILE, goals)
