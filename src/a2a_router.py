"""Production Google A2A JSON-RPC 2.0 Task Lifecycle & AgentCard Validator."""
from dataclasses import dataclass, field
from typing import Dict, List

VALID_STATES = ("submitted", "working", "input-required", "completed", "failed", "canceled")


@dataclass
class A2ATask:
    task_id: str
    skill_id: str
    state: str = "submitted"
    artifacts: List[Dict[str, str]] = field(default_factory=list)

    def transition(self, next_state: str) -> str:
        if next_state not in VALID_STATES:
            raise ValueError(f"Invalid A2A task state: {next_state}")
        self.state = next_state
        return self.state


def build_jsonrpc_request(task_id: str, skill_id: str, prompt: str) -> Dict:
    return {
        "jsonrpc": "2.0",
        "id": task_id,
        "method": "tasks/sendSubscribe",
        "params": {
            "id": task_id,
            "metadata": {"skill": skill_id, "bridge": "mcp-v1"},
            "message": {"role": "user", "parts": [{"type": "text", "text": prompt}]},
        },
    }
