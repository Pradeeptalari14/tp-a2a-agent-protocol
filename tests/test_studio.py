import json, pathlib
from src.a2a_router import A2ATask, build_jsonrpc_request


def test_agent_card_schema():
    card = json.loads(pathlib.Path("agent_card.json").read_text())
    assert card["capabilities"]["streaming"] is True
    assert len(card["skills"]) >= 2


def test_a2a_task_lifecycle():
    task = A2ATask(task_id="task-001", skill_id="k8s-incident-triage")
    assert task.transition("working") == "working"
    assert task.transition("completed") == "completed"
    req = build_jsonrpc_request("task-001", "k8s-incident-triage", "Inspect pod OOMKill")
    assert req["jsonrpc"] == "2.0"
    assert req["method"] == "tasks/sendSubscribe"
