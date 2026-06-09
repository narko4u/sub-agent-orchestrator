# Sub-Agent Orchestrator

### One AI agent can't be great at everything. Orchestrate a team of specialists instead.

---

**You have one AI agent. You ask it to write code, debug infrastructure, design architecture, review security, and draft documentation. It does all of it — but it's never the best at any of it.**

What if you could spawn the right specialist for each job?

**Sub-Agent Orchestrator** is a framework that turns your AI agent into a "general contractor." You keep one orchestrator agent that understands your goals, your business, and your constraints. It spawns specialist sub-agents — one for coding, one for security review, one for documentation — and synthesises their results into something coherent.

---

## The Problem

Modern AI agents are generalists. They can do everything, but they excel at nothing. Here's the trade-off:

| **Capability** | **Generalist Agent** | **Specialist Sub-Agent** |
|---|---|---|
| Code generation | Adequate. Knows syntax but misses patterns. | **Deep expertise.** Claude Code writes production-ready features. |
| Security audit | Surface-level. "This looks fine." | **Rigorous.** Dedicated reviewer catches every vulnerability. |
| Documentation | Verbose, misses technical nuance. | **Precise.** Documentarian captures exact API behaviour. |
| Architecture design | Plausible but shallow. | **Sound.** Lead architect considers trade-offs, scaling, failure modes. |
| Cost | One model for everything — expensive for simple tasks. | **Optimised.** Use cheap models (M3) for bulk work, premium models (Claude) for critical path. |

**The underlying problem:** The best model for creative brainstorming is different from the best model for code review, which is different from the best model for security analysis. Forcing one agent to do all of them means you're paying premium prices for grunt work and getting generalist answers for specialist questions.

---

## The Solution: Orchestrator Pattern

```
┌──────────────────────────────────────────────────────┐
│                 ORCHESTRATOR AGENT                    │
│  (Sovereign — understands goals, context, business)   │
│                                                       │
│  Receives task → decomposes → assigns → synthesises    │
└──┬──────┬──────┬──────┬──────┬──────┬──────┬──────┬───┘
   │      │      │      │      │      │      │      │
   ▼      ▼      ▼      ▼      ▼      ▼      ▼      ▼
┌─────┐┌─────┐┌─────┐┌─────┐┌─────┐┌─────┐┌─────┐┌─────┐
│SovE ││Claude││  M3  ││Codex││GPT  ││Opus ││Gemma││Kimi │
│(En- ││Code ││Bldr ││     ││     ││     ││     ││     │
│hanced)│     │      │     │     │     │     │     │
└─────┘└─────┘└─────┘└─────┘└─────┘└─────┘└─────┘└─────┘
```

The orchestrator:
1. **Receives** a complex task from the user
2. **Decomposes** it into sub-tasks matched to specialist strengths
3. **Assigns** each sub-task to the optimal sub-agent
4. **Collects** results from all specialists
5. **Synthesises** into a coherent final output

---

## What You Get

**The Framework:**
- `orchestrator.py` — The core orchestrator engine (decompose → assign → collect → synthesise)
- `spawners/` — Sub-agent spawner scripts for each specialist (Hermes delegate, Claude Code, OpenCode, etc.)
- `identities/` — SOUL.md templates for each sub-agent type (code builder, security reviewer, documentarian)
- `config.yaml` — Orchestrator configuration (model selection, cost optimisation, timeouts)

**The Docs:**
- Architecture deep-dive (how the pattern scales from 2 to 20 sub-agents)
- Usage guide (integration with Hermes, OpenCode, Claude Code, Codex)
- SOUL.md template (reusable identity document for any sub-agent)
- Cost optimisation guide (which model for which task, with real pricing)

---

## Use Cases

| **Scenario** | **Without Orchestrator** | **With Orchestrator** |
|---|---|---|
| Build a new feature | One agent writes everything. Mediocre code, no tests, sparse docs. | Claude writes the feature, SovE reviews the logic, M3 generates tests, documentarian writes docs. |
| Security audit | "Looks good to me." | Dedicated security sub-agent runs through OWASP checklist, flags every issue. |
| Large refactor | Agent loses context halfway through. | SovE plans the refactor, M3 executes the bulk changes, Claude reviews the diffs. |
| Cost management | All tasks hit the expensive model. | Simple tasks routed to cheap M3. Only critical path hits Claude. 80% cost reduction. |

---

## Quick Start

```bash
# Clone the public repo
git clone https://github.com/narko4u/sub-agent-orchestrator.git
cd sub-agent-orchestrator

# Run the demo
python3 public/quickstart.py

# Expected output:
# ┌─ Orchestrator received: "Write a Python Fibonacci function with tests"
# ├─ Task 1: Generate code (→ Claude Code Builder)
# ├─ Task 2: Review for edge cases (→ Sovereign-Enhanced)
# ├─ Task 3: Generate tests (→ M3 Builder)
# └─ Synthesised result: 3 files, all tests passing
```

---

## Architecture

See `docs/architecture.md` for the full deep-dive on:
- How tasks are decomposed
- How sub-agents are selected based on task type and cost
- How results are collected and synthesised
- How the orchestrator handles failures (timeout, error, hallucination)
- How to add new sub-agent types

---

## Pricing & Licensing

**Public Edition** (this repo) — MIT License
- Core orchestrator pattern
- Quickstart demo
- Template SOUL.md
- Architecture and usage docs

**Professional Edition** — Contact us
- Pre-built spawners for Claude Code, OpenCode, Codex, Hermes
- Production-ready SOUL.md identities
- Cost optimisation configs
- Multi-agent result synthesis with conflict resolution

---

*Built by Empire Labs Pty Ltd — Eddie Wade, CEO; Sovereign, Architect*
