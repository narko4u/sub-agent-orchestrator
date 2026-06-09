# Architecture

## Pattern Overview

The Sub-Agent Orchestrator implements a **General Contractor** pattern:

```
User Request
    │
    ▼
┌─────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR                          │
│                                                         │
│  Phase 1: DECOMPOSE                                      │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Task: "Build a web scraper"                     │    │
│  │ → [code, security_review, docs, tests]          │    │
│  └─────────────────────────────────────────────────┘    │
│                                                         │
│  Phase 2: ASSIGN                                        │
│  ┌─────────────────────────────────────────────────┐    │
│  │ code        → Claude Code (best at Python)       │    │
│  │ security    → SovE (best at analysis)            │    │
│  │ docs        → M3 (cheap, good prose)             │    │
│  │ tests       → M3 (cheap, good at edge cases)     │    │
│  └─────────────────────────────────────────────────┘    │
│                                                         │
│  Phase 3: COLLECT                                       │
│  ┌─────────────────────────────────────────────────┐    │
│  │ ← code.py (from Claude)                         │    │
│  │ ← review.md (from SovE)                         │    │
│  │ ← docs.md (from M3)                             │    │
│  │ ← test_fixture.py (from M3)                     │    │
│  └─────────────────────────────────────────────────┘    │
│                                                         │
│  Phase 4: SYNTHESISE                                    │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Merge code + fix from review                     │    │
│  │ Attach docs + tests                              │    │
│  │ Return coherent deliverable to user              │    │
│  └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
    │
    ▼
Final Output: Complete, reviewed, tested, documented
```

## Why This Works

### Cognitive Load Distribution
A single agent has finite attention. When it switches between writing code, reviewing its own work, and generating tests, it loses thread. Sub-agents keep single-threaded focus.

### Model Specialisation
Not all LLMs are equal. The Sub-Agent pattern lets you match the right model to the right task:

| Task Type | Best Model | Why |
|-----------|-----------|-----|
| Code generation | Claude Code | Superior at multi-file production code |
| Code review | SovE / DeepSeek | Strong analytical reasoning |
| Security audit | SovE | Rigorous, doesn't miss edge cases |
| Documentation | M3 / GPT | Cheap, good prose, 1M context |
| Test generation | M3 / Codex | Fast, cheap, exhaustive |
| Architecture planning | Claude Opus | Deep trade-off analysis |

### Cost Optimisation
```
Premium model tasks (Claude):  ~20% of workload
Cheap model tasks (M3):        ~60% of workload
Free/self-hosted tasks:        ~20% of workload
                              ──────────────
Estimated cost reduction:      ~60-80% vs using premium model for everything
```

### Fault Isolation
If a sub-agent hallucinates or produces bad output, the orchestrator catches it during synthesis. The bug doesn't propagate through the entire system because each sub-agent's output is reviewed independently before inclusion.

## Task Decomposition Strategy

The orchestrator decomposes tasks using a rules-based classification:

```python
TASK_TYPES = {
    "code":          ["write", "implement", "build", "refactor", "create"],
    "review":        ["review", "audit", "check", "validate", "inspect"],
    "tests":         ["test", "verify", "assert", "coverage"],
    "docs":          ["document", "explain", "describe", "write docs"],
    "security":      ["secure", "vulnerability", "OWASP", "CVE"],
    "architecture":  ["design", "architect", "plan", "scalability"],
}
```

Each sub-task gets routed to the agent with the best demonstrated performance for that type. The orchestrator tracks performance history and adjusts routing over time.

## Failure Handling

| Failure Mode | Behaviour |
|-------------|-----------|
| Sub-agent timeout | Retry once, then fail-graceful (note in output) |
| Empty response | Mark as "no result" and continue synthesis |
| Hallucinated output | Cross-reference with other sub-agents |
| All sub-agents fail | Return error to user with diagnostic |
