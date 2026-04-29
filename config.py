"""Configuration for Multi-Agent Collaborative Automation System."""
from typing import Dict

MODEL_CONFIG = {
    "primary": {"provider": "claude", "model": "claude-3-opus-20240229", "max_tokens": 128000, "temperature": 0.3},
    "secondary": {"provider": "openai", "model": "gpt-4-turbo", "max_tokens": 128000, "temperature": 0.3},
    "mimo": {"provider": "xiaomi", "model": "MiMo-V2.5-Pro", "max_tokens": 1000000, "temperature": 0.3},
}

AGENT_CONFIG = {
    "marketing": {"enabled": True, "workers": 3, "rate_limit": 100},
    "customer_service": {"enabled": True, "workers": 10, "rate_limit": 500},
    "data_analysis": {"enabled": True, "workers": 2, "rate_limit": 50},
}

WORKFLOW_CONFIG = {
    "max_parallel_tasks": 5, "task_timeout_seconds": 300,
    "retry_attempts": 3, "retry_delay_seconds": 5,
}

def get_model_config(provider: str = "primary") -> Dict:
    return MODEL_CONFIG.get(provider, MODEL_CONFIG["primary"])

def get_agent_config(name: str) -> Dict:
    return AGENT_CONFIG.get(name, {"enabled": True, "workers": 1})
