# Multi-Agent Collaborative Automation System

多Agent协同自动化运营系统 - A production-ready orchestrator for multi-agent automation.

## Architecture

```
┌─────────────────────────────────────────────┐
│                 Orchestrator                  │
│  Task Decomposition → Scheduling → Aggregation│
└──────┬──────────────┬──────────────┬─────────┘
       │              │              │
┌──────▼─────┐ ┌─────▼──────┐ ┌────▼─────────┐
│  Marketing  │ │ Customer   │ │ Data Analysis │
│   Agent     │ │ Service    │ │    Agent      │
│             │ │   Agent    │ │               │
│ • Profiling │ │ • Ticketing│ │ • Monitoring  │
│ • Campaigns │ │ • AutoReply│ │ • Trends     │
│ • Content   │ │ • Escalate │ │ • Optimize   │
└─────────────┘ └────────────┘ └──────────────┘
```

## Features

- **Multi-Agent Orchestration**: Coordinate specialized agents with parallel task execution
- **Plugin Architecture**: Easy to extend with new agent types
- **Dual-Model Support**: Claude 3.5 + GPT-4 / MiMo-V2.5-Pro hybrid inference
- **Async & Scalable**: asyncio-based, designed for high-throughput production use
- **Rich Workflow Engine**: DAG-based task scheduling with dependency management

## Quick Start

```bash
pip install -r requirements.txt
python main.py                      # Run interactive demo
python main.py --workflow examples/ecommerce_workflow.json  # Custom workflow
```

## Workflow Example

```python
from orchestrator import Orchestrator
orch = Orchestrator()
result = await orch.execute_workflow({
    "tasks": [
        {"id": "t1", "agent": "data_analysis", "type": "monitor", "data": {...}},
        {"id": "t2", "agent": "marketing", "type": "campaign_generation", "data": {...}},
    ],
    "parallel_groups": [["t1", "t2"]],
})
```

## Extending

Create a new agent by extending `BaseAgent`:

```python
from agents.base_agent import BaseAgent

class MyAgent(BaseAgent):
    async def execute(self, task):
        # Your logic here
        return {"status": "success", "data": result}
```

## License

MIT
