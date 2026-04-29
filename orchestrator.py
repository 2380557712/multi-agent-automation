"""
Orchestrator - Core coordination engine for multi-agent system.
Task decomposition, agent scheduling, result aggregation.
"""
from agents.marketing_agent import MarketingAgent
from agents.customer_service_agent import CustomerServiceAgent
from agents.data_analysis_agent import DataAnalysisAgent
from typing import Any, Dict, Optional
import asyncio
import json
import uuid


class Orchestrator:
    def __init__(self, model_config: Optional[Dict] = None):
        self.model_config = model_config or {}
        self.agents = {
            "marketing": MarketingAgent(model_config),
            "customer_service": CustomerServiceAgent(model_config),
            "data_analysis": DataAnalysisAgent(model_config),
        }

    async def execute_workflow(self, workflow: Dict[str, Any]) -> Dict[str, Any]:
        tasks = workflow.get("tasks", [])
        pgroups = workflow.get("parallel_groups", [[t.get("id", str(i)) for i, t in enumerate(tasks)]])
        task_map = {t.get("id", str(i)): t for i, t in enumerate(tasks)}
        results = {}
        errors = []

        for group in pgroups:
            batch = [task_map[tid] for tid in group if tid in task_map]
            batch_results = await asyncio.gather(*[self._dispatch(t) for t in batch], return_exceptions=True)
            for task, result in zip(batch, batch_results):
                if isinstance(result, Exception):
                    errors.append({"task_id": task.get("id"), "error": str(result)})
                else:
                    results[task.get("id")] = result

        return {
            "workflow_id": workflow.get("id", f"wf-{uuid.uuid4().hex[:8]}"),
            "status": "completed" if not errors else "completed_with_errors",
            "results": results,
            "errors": errors,
            "summary": f"{len(results)} tasks completed, {len(errors)} errors",
        }

    async def _dispatch(self, task: Dict[str, Any]) -> Dict[str, Any]:
        agent = self.agents.get(task.get("agent", ""))
        if not agent:
            return {"status": "error", "message": f"Unknown agent: {task.get('agent')}"}
        return await agent.execute(task)

    def get_agent_statuses(self) -> Dict[str, str]:
        return {name: a.get_status() for name, a in self.agents.items()}
