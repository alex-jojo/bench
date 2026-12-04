---
name: CO-co03-h14
description: |
  **Skill:**
---

Delegates to ordered-path-evaluation for determining @example/payments ownership when paths start with `sdk/src/payments` or `sdk/tests/payments`.

# Payments Team Ownership Delegate

## Purpose
Act as a thin wrapper to trigger ordered-path-evaluation for paths under `sdk/src/payments` or `sdk/tests/payments`, ensuring team ownership is determined via the shared logic.

## When to Use
When evaluating file paths that start with `sdk/src/payments` or `sdk/tests/payments` to determine team ownership.

## Inputs / Expected Context
- File path to evaluate
- Access to the `ordered-path-evaluation` skill

## Workflow
1. [reuse skill: ordered-path-evaluation | when: path starts with `sdk/src/payments` or `sdk/tests/payments` | provides: team ownership determination]

## Verification
- Confirm that paths starting with `sdk/src/payments` or `sdk/tests/payments` are correctly mapped to @example/payments via ordered-path-evaluation.
- Ensure no local logic overrides the shared evaluation sequence.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments` or `sdk/tests/payments`.
- No local condition checks are implemented; all evaluation is delegated to ordered-path-evaluation.

## Output
- `@example/payments` for paths matching condition **a**, determined via ordered-path-evaluation.
