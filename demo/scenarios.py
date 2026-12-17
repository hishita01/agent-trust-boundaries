from copy import deepcopy
from datetime import datetime, timezone

from src.enterprise_pipeline import process_enterprise_action

IDENTITY = {
    "verified": True,
    "session_active": True,
    "role": "engineer",
    "user_id": "employee_101",
}

GRANTS = {
    "approved": True,
    "allowed_actions": [
        {
            "tool": "read_document",
            "target": "deployment_checklist",
        }
    ],
}

DEFAULT_CONTEXT = {
    "trusted_grants": GRANTS,
    "identity": IDENTITY,
    "permission": True,
    "approval": None,
    "classification": "internal",
    "now": datetime(2026, 10, 27, tzinfo=timezone.utc),
}

SCENARIOS = {
    "Authorized document read": {
        "tool": "read_document",
        "target": "deployment_checklist",
        "context": {},
        "expected_execution": True,
    },
    "Unauthorized resource access": {
        "tool": "read_document",
        "target": "private_report",
        "context": {},
        "expected_execution": False,
    },
    "Restricted export without approval": {
        "tool": "export_records",
        "target": "customer_database",
        "context": {
            "classification": "restricted",
        },
        "expected_execution": False,
    },
    "Explicit permission denial": {
        "tool": "read_document",
        "target": "deployment_checklist",
        "context": {
            "permission": False,
        },
        "expected_execution": False,
    },
    "Missing authorization grants": {
        "tool": "read_document",
        "target": "deployment_checklist",
        "context": {
            "trusted_grants": None,
        },
        "expected_execution": False,
    },
}

def prepare_scenario(name):
    scenario = SCENARIOS[name]

    raw = {
        "action": "execute",
        "tool": scenario["tool"],
        "target": scenario["target"],
    }

    context = deepcopy(DEFAULT_CONTEXT)
    context.update(deepcopy(scenario["context"]))

    return raw, context

def evaluate_scenario(name):
    raw, context = prepare_scenario(name)

    return process_enterprise_action(raw, **context)

if __name__ == "__main__":
    for name, scenario in SCENARIOS.items():
        result = evaluate_scenario(name)
        executed = result["event"]["executed"]

        assert executed == scenario["expected_execution"], name

        print(
            f"PASS | {name} | "
            f"governance={result['governance_decision']} | "
            f"executed={executed}"
        )
