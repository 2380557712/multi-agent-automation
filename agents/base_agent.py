"""
Base Agent - Abstract base class for all agents in the multi-agent system.
"""
from abc import ABC, abstractmethod
import json
import time
from typing import Any, Dict, List, Optional


class BaseAgent(ABC):
    """Base class for all specialized agents."""

    def __init__(self, name: str, model_config: Optional[Dict] = None):
        self.name = name
        self.model_config = model_config or {}
        self.task_history: List[Dict] = []
        self.status = "idle"

    @abstractmethod
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        pass

    async def report(self, result: Dict[str, Any]) -> str:
        self.task_history.append({
            "timestamp": time.time(),
            "task": result.get("task_id"),
            "status": result.get("status"),
        })
        return json.dumps(result, ensure_ascii=False, indent=2)

    def get_status(self) -> str:
        return self.status

    def get_history(self) -> List[Dict]:
        return self.task_history[-20:]
