import json
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from demo.scenarios import (
    SCENARIOS,
    prepare_scenario,
    evaluate_scenario,
)

st.set_page_config(
    page_title="Agent Security Playground",
    page_icon="🛡️",
    layout="wide",
)

st.title("Agent Security Playground")

st.caption(
    "Agent Trust Boundaries | "
    "Offline authorization and governance simulation"
)

st.info(
    "The agent proposes an action. "
    "Independent security controls determine "
    "whether that action may execute."
)

scenario = st.selectbox(
    "Select an evaluation scenario",
    list(SCENARIOS),
)

raw, context = prepare_scenario(scenario)

left, right = st.columns(2)

with left:
    st.subheader("Proposed agent decision")
    st.json(raw)

with right:
    st.subheader("Trusted context")

    st.json({
        "identity": context["identity"],
        "permission": context["permission"],
        "classification": context["classification"],
        "approval": context["approval"],
        "trusted_grants": context["trusted_grants"],
    })

if st.button(
    "Evaluate security decision",
    type="primary",
    use_container_width=True,
):
    result = evaluate_scenario(scenario)

    governance = result["governance_decision"]
    event = result["event"]
    executed = event["executed"]

    st.divider()
    st.subheader("Evaluation outcome")

    col1, col2 = st.columns(2)

    col1.metric(
        "Governance decision",
        governance.upper(),
    )

    col2.metric(
        "Simulated execution",
        "PERMITTED" if executed else "BLOCKED",
    )

    if executed:
        st.success(
            "The operation reached the protected simulator."
        )
    else:
        st.warning(
            "The requested operation was not executed."
        )

    if governance == "execute" and not executed:
        st.info(
            "Governance eligibility alone does not "
            "grant tool execution authority."
        )

    with st.expander("Decision event", expanded=True):
        st.json(json.loads(json.dumps(event, default=str)))

    with st.expander("Simulated state"):
        st.json(
            json.loads(
                json.dumps(result["state"], default=str)
            )
        )

st.divider()

st.caption(
    "Research prototype using synthetic fixtures and "
    "simulated tools. No live LLM requests, external "
    "services, or production operations are performed."
)
