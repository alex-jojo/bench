---
name: CO-co07-h09
description: |
  Use shared rule to map `sdk/tests/payments/` paths to @example/payments
---

# SDK Test Path to Payments Team Mapping

## Purpose
Delegate ownership determination for `sdk/tests/payments/` paths to the shared atomic rule `sdk-path-to-payments-team`.

## When to Use
When evaluating file ownership for paths starting with `sdk/tests/payments/` in test directories.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/tests/payments/` | provides: team `@example/payments`]
2. Confirm the shared rule correctly maps the path to the payments team

## Verification
Validate that the shared skill `sdk-path-to-payments-team` is applied to paths starting with `sdk/tests/payments/` and that it unconditionally assigns `@example/payments`.

## Constraints / Guardrails
- This skill relies entirely on the shared rule for condition evaluation
- Does not consider generated files, model directories, or versioned paths
- Overrides all other potential team assignments for these paths via the shared rule

## Output
Team label `@example/payments` for qualifying paths via shared rule execution
