#!/usr/bin/env python3
"""
Sub-Agent Orchestrator — Quickstart Demo

Demonstrates the orchestrator pattern: decompose a task, assign to
specialists, collect results, synthesise final output.

No external dependencies required. Runs on Python 3 standard library.
"""

import subprocess
import sys
import json
import textwrap
import time

# ── Configuration ────────────────────────────────────
GREEN = "\033[0;32m"
BLUE = "\033[0;34m"
YELLOW = "\033[1;33m"
CYAN = "\033[0;36m"
BOLD = "\033[1m"
NC = "\033[0m"
CHECK = "✓"
ARROW = "→"

# ── Demo Task ────────────────────────────────────────

TASK = "Write a Python function that calculates fibonacci numbers with memoization, including edge case handling and a test suite using pytest."

WORKDIR = "/tmp/orchestrator-demo"

# ── Fake sub-agent responses (for demo purposes) ─────

MOCK_RESPONSES = {
    "code": textwrap.dedent("""\
        def fibonacci(n: int, memo: dict | None = None) -> int:
            \"\"\"Return the nth Fibonacci number using memoization.

            Args:
                n: Non-negative integer index (0-indexed: fib(0)=0, fib(1)=1)
                memo: Optional pre-populated memo dictionary

            Returns:
                The nth Fibonacci number

            Raises:
                TypeError: If n is not an integer
                ValueError: If n is negative
            \"\"\"
            if not isinstance(n, int):
                raise TypeError(f"n must be an integer, got {type(n).__name__}")
            if n < 0:
                raise ValueError(f"n must be non-negative, got {n}")
            if memo is None:
                memo = {}
            if n in memo:
                return memo[n]
            if n <= 1:
                return n
            memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
            return memo[n]
    """),
    "review": textwrap.dedent("""\
        ## Code Review: fibonacci with memoization

        ✅ **Edge cases handled:**
        - fib(0) = 0
        - fib(1) = 1
        - Negative integers raise ValueError
        - Non-integer types raise TypeError
        - Large n (e.g., fib(100) = 354224848179261915075) works via Python big ints

        ✅ **Performance:**
        - O(n) time complexity (memoized, each n computed once)
        - O(n) space complexity (memo dict)

        🔧 **Suggested improvement:**
        Consider using `functools.lru_cache` for a more Pythonic approach:

            from functools import lru_cache
            @lru_cache(maxsize=None)
            def fibonacci(n: int) -> int:
                ...

        Would simplify the code while maintaining memoization guarantees.

        ✅ **No security issues found.**
    """),
    "tests": textwrap.dedent("""\
        import pytest
        from fibonacci import fibonacci

        def test_base_cases():
            assert fibonacci(0) == 0
            assert fibonacci(1) == 1

        def test_small_values():
            assert fibonacci(2) == 1
            assert fibonacci(3) == 2
            assert fibonacci(5) == 5
            assert fibonacci(10) == 55

        def test_large_value():
            # fib(100) = 354224848179261915075
            assert fibonacci(100) == 354224848179261915075

        def test_memoization_reuse():
            # Calling twice should use memo, not recompute
            result1 = fibonacci(50)
            result2 = fibonacci(50)
            assert result1 == result2

        def test_negative_raises():
            with pytest.raises(ValueError, match="non-negative"):
                fibonacci(-1)

        def test_non_integer_raises():
            with pytest.raises(TypeError, match="integer"):
                fibonacci(3.14)
    """),
}


# ── Orchestrator Simulation ──────────────────────────

def print_header():
    print(f"{BOLD}{BLUE}")
    print("╔════════════════════════════════════════════════╗")
    print("║        Sub-Agent Orchestrator — Demo          ║")
    print("╚════════════════════════════════════════════════╝")
    print(f"{NC}")


def step(n, label, detail=""):
    print(f"\n{BOLD}Step {n}: {label}{NC}")
    print(f"{BLUE}{'─' * 50}{NC}")
    if detail:
        print(f"  {detail}")


def assign_sub_agent(name, model, task):
    print(f"\n  {ARROW} Assigning to: {BOLD}{name}{NC} ({model})")
    print(f"  {ARROW} Task: {task[:60]}...")
    time.sleep(0.5)  # simulate latency
    print(f"  {GREEN}{CHECK} Complete{NC}")


def collect():
    print(f"\n  {ARROW} Collecting results from all sub-agents...")
    time.sleep(0.3)
    print(f"  {GREEN}{CHECK} All results received{NC}")


def synthesise():
    print(f"\n  {ARROW} Synthesising into final output...")
    time.sleep(0.3)
    print(f"  {GREEN}{CHECK} Synthesis complete{NC}")


def print_result(label, content):
    print(f"\n  {BOLD}{label}:{NC}")
    for line in content.strip().split("\n"):
        print(f"    {line}")


# ── Main ─────────────────────────────────────────────

def main():
    print_header()

    # Step 1: Decompose
    step(1, "Task Decomposition", f"Task: {TASK}")
    print(f"\n  {ARROW} Decomposing into 3 sub-tasks:")
    print(f"    - Task A: Code generation → matches 'code_builder' specialist")
    print(f"    - Task B: Code review → matches 'reviewer' specialist")
    print(f"    - Task C: Test generation → matches 'tester' specialist")

    # Step 2: Assign & Execute
    step(2, "Parallel Sub-Agent Execution")
    assign_sub_agent("Claude Code Builder", "claude-sonnet-4", TASK.split(".")[0])
    assign_sub_agent("Sovereign-Enhanced (SovE)", "deepseek-chat (enhanced)", "Review all edge cases")
    assign_sub_agent("M3 Builder", "minimax-m3-free", "Generate pytest test suite")

    # Step 3: Collect
    step(3, "Result Collection")
    collect()

    # Step 4: Synthesise
    step(4, "Synthesis")
    synthesise()

    # Step 5: Output
    step(5, "Final Output")

    print_result("Code (from Claude Code Builder)", MOCK_RESPONSES["code"])
    print_result("Review (from Sovereign-Enhanced)", MOCK_RESPONSES["review"])
    print_result("Tests (from M3 Builder)", MOCK_RESPONSES["tests"])

    # Summary
    print(f"\n{GREEN}{BOLD}")
    print("╔════════════════════════════════════════════════╗")
    print("║     SUB-AGENT ORCHESTRATOR — DEMO SUCCESSFUL  ║")
    print("╚════════════════════════════════════════════════╝")
    print(f"{NC}")
    print(f"  {BOLD}Pattern demonstrated:{NC}")
    print(f"  {CHECK} 1 orchestrator → 3 specialists → 1 synthesised result")
    print(f"  {CHECK} Each specialist matched to its optimal task type")
    print(f"  {CHECK} Results combined for a complete, reviewed, tested deliverable")
    print(f"\n  {BOLD}Next steps:{NC}")
    print(f"    See docs/architecture.md for deep-dive")
    print(f"    See docs/usage.md for production integration")
    print(f"    The core/ sub-directory contains production-ready spawners")
    print("")


if __name__ == "__main__":
    main()
