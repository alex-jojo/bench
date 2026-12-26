---
name: CO-co07-h19
description: |
  **Skill**: Delegate payments module ownership determination to shared atomic rule for `sdk/src/payments/` and `sdk/tests/payments/` paths.
---

# SDK Path to Payments Team Mapping (Delegated)

## Purpose
Delegate ownership determination for `payments` module files under `sdk/src/` or `sdk/tests/` to a shared atomic rule.

## When to Use
When evaluating file ownership for paths that start with `sdk/src/payments/` or `sdk/tests/payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment `@example/payments`]
2. Apply the result of the reuse reference to determine the owning team

## Verification
Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and that the reuse reference correctly returns `@example/payments`.

## Constraints / Guardrails
- This rule applies only when `payments` is the immediate directory after `sdk/src/` or `sdk/tests/`
- Delegates all logic to `sdk-path-to-payments-team` for consistency
- Overrides all other potential team assignments for these paths

## Output
Team label `@example/payments` for qualifying paths
