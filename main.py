"""
Multi-Agent Collaborative Automation System - Entry Point
"""
import asyncio
import json
import argparse
from orchestrator import Orchestrator
from config import get_model_config

DEMO_WORKFLOW = {
    "id": "demo-ecommerce",
    "tasks": [
        {"id": "t1", "agent": "data_analysis", "type": "monitor", "data": {"metrics": {"dau": 45200, "conversion": 3.8, "cart_abandon": 42}, "thresholds": {"cart_abandon": 35}}},
        {"id": "t2", "agent": "marketing", "type": "user_profiling", "data": {"user_ids": ["u1","u2","u3","u4","u5"]}},
        {"id": "t3", "agent": "marketing", "type": "campaign_generation", "data": {"audience": "high_value", "budget": 120000}},
        {"id": "t4", "agent": "customer_service", "type": "ticket_classification", "data": {"content": "Urgent: Payment failed, order stuck"}},
        {"id": "t5", "agent": "data_analysis", "type": "trend_analysis", "data": {"history": [{"date":"2026-04-01","value":100},{"date":"2026-04-08","value":145},{"date":"2026-04-15","value":132},{"date":"2026-04-22","value":168},{"date":"2026-04-29","value":185}]}},
        {"id": "t6", "agent": "marketing", "type": "content_personalization", "data": {"users":[{"user_id":"u1","segment":"high_value"},{"user_id":"u2","segment":"vip"}],"templates":["sale_v1"]}},
        {"id": "t7", "agent": "data_analysis", "type": "optimization", "data": {"analysis": {"trends":[{"metric":"cart_abandon","direction":"upward","change_pct":8.3}]}}},
    ],
    "parallel_groups": [["t1","t2"],["t3","t4","t5"],["t6","t7"]],
}

async def run_workflow(path: str):
    with open(path) as f:
        wf = json.load(f)
    orch = Orchestrator(model_config=get_model_config("mimo"))
    print(f"[Orchestrator] Running: {wf.get('id','unnamed')}")
    result = await orch.execute_workflow(wf)
    print(json.dumps(result, ensure_ascii=False, indent=2))

async def interactive():
    orch = Orchestrator(model_config=get_model_config("mimo"))
    print("="*50)
    print("Multi-Agent Collaborative Automation System")
    print("="*50)
    print(f"Tasks: {len(DEMO_WORKFLOW['tasks'])}, Groups: {len(DEMO_WORKFLOW['parallel_groups'])}")
    result = await orch.execute_workflow(DEMO_WORKFLOW)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("[Done]")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--workflow", "-w", help="Path to workflow JSON")
    parser.add_argument("--interactive", "-i", action="store_true", help="Demo mode")
    args = parser.parse_args()
    if args.workflow:
        asyncio.run(run_workflow(args.workflow))
    else:
        asyncio.run(interactive())
