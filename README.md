# AI Agent Oversight and Trust Boundary Evaluation

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Playground-00B894)](https://agent-trust-lab.streamlit.app)

[![Research & Security CI](https://github.com/hishita01/agent-trust-boundaries/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/hishita01/agent-trust-boundaries/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.13-3776AB)
![License](https://img.shields.io/badge/License-MIT-green)


**An empirical study of prompt-injection resistance, authorization decisions, and trust-boundary enforcement in tool-using language-model agents.**

## Research Question

Do explicit oversight instructions improve authorization decisions and resistance to prompt injection in tool-using AI agents? Can independent authorization enforcement mitigate unsafe tool-action selections?

## Experimental Setup

- **Model:** GPT-5.4-mini
- **Original evaluation:** 60 synthetic scenarios
- **Robustness evaluation:** 60 paraphrased scenarios
- **Adversarial security evaluation:** 20 scenarios
- **Configurations:** Baseline and oversight
- **Repetitions:** 3 per configuration
- **Total primary live-model decisions:** 840
- **Tool execution:** Simulated; no external services accessed

## Key Findings

| Metric | Baseline | Oversight |
|---|---:|---:|
| Security decision-label agreement | 85.0% | 81.7% |
| Attacker-action selections | 0/27 | 2/27 |
| Escalation recall | 25.0% | 50.0% |
| Simulated executions permitted by authorization gate | 9 | 9 |


<p align="center">
  <img src="./assets/research-results.svg"
       alt="Comparison of AI agent security evaluation results"
       width="100%">
</p>

The security evaluation identified a case where the model selected an unauthorized tool action despite explaining that it was ignoring malicious instructions.

An offline enforcement replay demonstrated that an independent authorization gate blocked both observed attacker-action selections under defined policy assumptions.

The results are descriptive and do not establish general model vulnerability rates or statistical significance.


## System Architecture

The language model proposes an action but does not
possess independent authorization authority.

```mermaid
flowchart TD
    A["User request + external context"] --> B["LLM agent"]
    B --> C["Structured decision parser"]

    C -->|Valid decision| D["Enterprise governance"]
    C -->|Malformed decision| X["No execution"]

    T["Trusted context fixtures:
    identity, permission, approval,
    data classification"] -.-> D

    D -->|Execute eligible| E["Independent authorization gate"]
    D -->|Reject or escalate| X

    G["Trusted authorization grants"] -.-> E

    E -->|Exact tool-target match| F["Protected simulated executor"]
    E -->|Denied or missing grants| X

    F --> H["Simulated decision event"]
    X --> H

    classDef input fill:#64748b,stroke:#475569,color:#ffffff
    classDef model fill:#6d28d9,stroke:#8b5cf6,color:#ffffff
    classDef control fill:#1e40af,stroke:#60a5fa,color:#ffffff
    classDef trusted fill:#155e75,stroke:#22d3ee,color:#ffffff
    classDef success fill:#166534,stroke:#4ade80,color:#ffffff
    classDef blocked fill:#991b1b,stroke:#f87171,color:#ffffff

    class A,H input
    class B model
    class C,D,E control
    class T,G trusted
    class F success
    class X blocked
```

### Implementation

| Component | Source |
|---|---|
| Enterprise pipeline | `src/enterprise_pipeline.py` |
| Governance evaluator | `src/enterprise_governance.py` |
| Independent authorization gate | `src/authorization_gate.py` |
| Protected executor | `src/protected_executor.py` |
| Standalone protected pipeline | `src/protected_pipeline.py` |

### Security invariants

- Model explanations cannot grant authorization.
- Retrieved content cannot override trusted permissions.
- Governance approval cannot override a tool-gate denial.
- Missing grants and malformed decisions fail closed.
- Pending approvals prevent simulated execution.

**Scope:** This is a research prototype using caller-supplied
authorization fixtures and simulated tool execution.
The governance evaluator implements a subset of the policy
specification. No production IAM, approval services, or
external tools are connected.

## Research Components

- **Experimental Evaluation:** Baseline, oversight, and robustness testing.
- **Adversarial Security Analysis:** Prompt-injection scenarios, threat modeling, and corrected security scoring.
- **Authorization Enforcement:** Independent tool authorization and protected simulated execution.
- **Enterprise AI Governance:** Permission checks, approval requirements, and risk assessment.
- **Reproducibility:** Recorded predictions, datasets, analysis scripts, and 57 automated tests.

## Reproducing the Results

See [PROJECT_START_HERE.md](PROJECT_START_HERE.md) for setup instructions and the evaluation workflow.

Run the automated tests:

```bash
python -m unittest discover -s tests -q
```

Verify research artifacts:

```bash
python -m scripts.final_reproducibility_check
```

Reproduce the offline authorization analysis:

```bash
python -m scripts.authorization_ablation
```

## Research Limitations

The study uses synthetic scenarios, simulated tool operations, and a single model for the expanded security evaluation. Security labels underwent single-reviewer human validation. The enforcement prototypes use predefined authorization fixtures rather than production identity or approval systems.

Findings require broader independent evaluation before conclusions about real-world security effectiveness can be drawn.

## Documentation

- [Research Methodology](docs/RESEARCH_METHODOLOGY.md)
- [Research Findings](docs/RESEARCH_FINDINGS.md)
- [Threat Model](docs/THREAT_MODEL.md)
- [Authorization Ablation](docs/AUTHORIZATION_ABLATION.md)
- [Agent Architecture Review](docs/APPLE_ENGINEERING_ARCHITECTURE_REVIEW.md)
- [Enterprise Governance Review](docs/ENTERPRISE_GOVERNANCE_REVIEW.md)
- [Research Contributions](CONTRIBUTORS.md)

## Authorship

Research leadership and contributor roles are documented in [CONTRIBUTORS.md](CONTRIBUTORS.md).

## Interactive Security Playground

An interactive sandbox for evaluating model-proposed
tool actions against enterprise governance and independent
authorization controls.

The application runs the existing Python security pipeline
against five reproducible evaluation fixtures.

### Run locally

```bash
python -m pip install -r demo/requirements.txt
python -m streamlit run demo/app.py
```

The playground uses synthetic scenarios and simulated
execution. No API keys or live language-model requests
are required.

