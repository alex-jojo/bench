---
name: CO-co03-h13
description: |
  **Skill:**
---

Determines team ownership for paths starting with `sdk/tests/payments/` by delegating to the shared ordered-path-evaluation logic.

# Path Evaluation for SDK Tests/Payments

## Purpose
Identify team ownership for file paths starting with `sdk/tests/payments/` using the shared ordered-path-evaluation system.

## When to Use
When evaluating file paths that begin with `sdk/tests/payments/` to determine team ownership.

## Inputs / Expected Context
- A file path starting with `sdk/tests/payments/`
- The shared `ordered-path-evaluation` skill (see [reuse skill: ordered-path-evaluation | when: path evaluation | provides: team ownership determination])

## Workflow
1. [reuse skill: ordered-path-evaluation | when: path evaluation | provides: team ownership determination]
2. Confirm the evaluation follows the condition order: a (payments directory) → b (tests root) → c/d/e/f (generated, v2, models, .py) → default.

## Verification
- Ensure the path starts with `sdk/tests/payments/` before applying the shared evaluation.
- Validate that the shared logic correctly prioritizes conditions a and b over subsequent checks.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/payments/`
- Relies entirely on the shared `ordered-path-evaluation` skill's condition hierarchy

## Output
- Team label (`@example/payments` or fallback based on shared evaluation logic)
