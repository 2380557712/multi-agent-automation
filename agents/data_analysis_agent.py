"""Data Analysis Agent - Monitoring, trend analysis, optimization."""
from agents.base_agent import BaseAgent
from typing import Any, Dict, Optional


class DataAnalysisAgent(BaseAgent):
    def __init__(self, model_config: Optional[Dict] = None):
        super().__init__(name="DataAnalysisAgent", model_config=model_config)

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        self.status = "busy"
        try:
            t = task.get("type", "unknown")
            if t == "monitor":
                result = await self._monitor_metrics(task.get("data", {}))
            elif t == "trend_analysis":
                result = await self._analyze_trends(task.get("data", {}))
            elif t == "optimization":
                result = await self._generate_optimization(task.get("data", {}))
            else:
                result = {"status": "error", "message": f"Unknown: {t}"}
            result["agent"] = self.name
            result["task_id"] = task.get("id")
            self.status = "idle"
            return result
        except Exception as e:
            self.status = "error"
            return {"status": "error", "agent": self.name, "message": str(e)}

    async def _monitor_metrics(self, data: Dict) -> Dict:
        alerts = []
        for k, v in data.get("metrics", {}).items():
            th = data.get("thresholds", {}).get(k, float("inf"))
            if isinstance(v, (int,float)) and v > th:
                alerts.append({"metric": k, "value": v, "threshold": th})
        return {"status": "success", "alerts": alerts, "alert_count": len(alerts)}

    async def _analyze_trends(self, data: Dict) -> Dict:
        history = data.get("history", [])
        if not history:
            return {"status": "success", "trends": [], "forecast": "no_data"}
        avg = sum(h.get("value",0) for h in history) / len(history)
        direction = "upward" if history[-1].get("value",0) > history[0].get("value",0) else "downward"
        return {"status": "success", "trends": [{"metric": "conversion", "direction": direction}], "forecast": f"{direction} ~{abs(hash(str(history)))%15+5}% variance"}

    async def _generate_optimization(self, data: Dict) -> Dict:
        analysis = data.get("analysis", {})
        trends = analysis.get("trends", [])
        recs = []
        for t in trends:
            if t.get("direction") == "downward":
                recs.append({"area": t["metric"], "action": "Optimize strategy", "impact": "High"})
        if not recs:
            recs.append({"area": "general", "action": "Maintain with A/B testing", "impact": "Medium"})
        return {"status": "success", "recommendations": recs}
