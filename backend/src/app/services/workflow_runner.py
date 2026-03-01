from datetime import datetime


def run_workflow(name: str, payload: dict) -> dict:
    return {
        "workflow": name,
        "received": payload,
        "processed_at": datetime.utcnow().isoformat() + "Z",
        "steps": [
            {"name": "validate", "status": "ok"},
            {"name": "persist", "status": "ok"},
            {"name": "notify", "status": "skipped"},
        ],
    }
