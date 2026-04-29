"""Customer Service Agent - Ticket classification, auto-reply, escalation."""
from agents.base_agent import BaseAgent
from typing import Any, Dict, Optional


class CustomerServiceAgent(BaseAgent):
    def __init__(self, model_config: Optional[Dict] = None):
        super().__init__(name="CustomerServiceAgent", model_config=model_config)

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        self.status = "busy"
        try:
            t = task.get("type", "unknown")
            if t == "ticket_classification":
                result = await self._classify_ticket(task.get("data", {}))
            elif t == "auto_reply":
                result = await self._generate_reply(task.get("data", {}))
            elif t == "escalation":
                result = await self._escalate_ticket(task.get("data", {}))
            else:
                result = {"status": "error", "message": f"Unknown: {t}"}
            result["agent"] = self.name
            result["task_id"] = task.get("id")
            self.status = "idle"
            return result
        except Exception as e:
            self.status = "error"
            return {"status": "error", "agent": self.name, "message": str(e)}

    async def _classify_ticket(self, data: Dict) -> Dict:
        content = data.get("content", "")
        cats = ["billing", "technical", "general", "complaint"]
        urgency = "high" if any(w in content.lower() for w in ["urgent","error","broken"]) else "normal"
        cat = cats[abs(hash(content)) % len(cats)]
        return {"status": "success", "classification": {"category": cat, "urgency": urgency, "confidence": 0.87, "department": "tech_support" if urgency=="high" else "cs"}}

    async def _generate_reply(self, data: Dict) -> Dict:
        cls = data.get("classification", {})
        cat = cls.get("category", "general")
        replies = {"billing": "Billing breakdown...", "technical": "Troubleshooting steps...", "complaint": "We apologize and have escalated...", "general": "Thanks for reaching out..."}
        return {"status": "success", "reply": replies.get(cat, replies["general"])}

    async def _escalate_ticket(self, data: Dict) -> Dict:
        ticket = data.get("ticket", {})
        history = data.get("history", [])
        return {"status": "escalated", "summary": f"Ticket #{ticket.get('id')} escalated after {len(history)} turns", "assigned_to": "human_agent_queue"}
