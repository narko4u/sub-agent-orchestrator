# Usage Guide

## Installation

```bash
git clone https://github.com/narko4u/sub-agent-orchestrator.git
cd sub-agent-orchestrator
python3 public/quickstart.py
```

## Integration

### With Hermes Agent

The orchestrator pattern is natively supported via Hermes `delegate_task`:

```python
from hermes_tools import delegate_task

# The orchestrator spawns specialists
results = delegate_task(
    tasks=[
        {"goal": "Write fibonacci function", "toolsets": ["terminal", "file"]},
        {"goal": "Review code for edge cases", "toolsets": ["terminal"]},
        {"goal": "Generate test suite", "toolsets": ["terminal", "file"]},
    ],
    context="""You are a specialist sub-agent for Empire Labs.
    Your identity is defined in your SOUL.md.""",
)
```

### With OpenCode / Claude Code / Codex

Each sub-agent can be spawned via its native CLI:

```bash
# Clone the spawner scripts from core/ into your project
python3 spawner/sovE.py "Review this PR for security issues"
bash spawner/m3_builder.sh "Generate test suite for fibonacci.py"
claude -p "Write a production-grade fibonacci function with type hints"
```

### With Custom Agents

Use the SOUL.md template to define any new sub-agent type:

```bash
# 1. Copy the template
cp templates/soul-template.md identities/my-specialist-soul.md

# 2. Customise the identity, chain of command, and rules
# 3. Point the spawning mechanism to this SOUL.md
# 4. Register the new specialist in orchestrator config
```

## Adding a New Sub-Agent Type

1. Create a SOUL.md for the new agent (use `docs/template-soul.md`)
2. Write a spawner script (`core/spawners/<name>_spawn.sh` or `.py`)
3. Register it in the orchestrator's task-type routing
4. Test with a simple task in its domain

## Best Practices

1. **Start with 2-3 specialists** — don't over-engineer. Claude for code, M3 for cheap tasks, SovE for analysis.
2. **Define clear boundaries** — each specialist's SOUL.md should clearly state what it does and doesn't do.
3. **Iterate based on cost data** — if one specialist consistently produces better output for a task type, route more of that type to it.
4. **Track failures** — if a sub-agent frequently times out or produces bad output, investigate before routing more work.
5. **Synthesis is the hard part** — the orchestrator's primary value is in combining specialist outputs into coherent results. Invest in the synthesis prompt.
