---
name: CO-co11-h08
description: |
  Delegate team assignment for `sdk/src/payments/` and `sdk/tests/payments/` paths to the shared priority-based logic.
---

# Priority-Based Payments Path-to-Team Mapping (Delegated)

## Purpose
Assign file paths to `@example/payments` by checking if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, using the shared priority-based hierarchy.

## When to Use
When evaluating file paths that start with `sdk/src/` or `sdk/tests/` and the next directory component is `payments`.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`)

## Workflow
1. [reuse skill: priority-based-path-to-team-mapping | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths like `sdk/src/payments/models/transaction.py` and `sdk/tests/payments/v1/custom/models/refund.test.ts` are assigned to `@example/payments` via the shared logic, ignoring deeper directories and filename extensions.

## Constraints / Guardrails
- Only applies to paths where `payments` is the immediate next directory after `sdk/src/` or `sdk/tests/`.
- Fully delegates to the shared priority-based logic for consistent team assignment.
- Does not evaluate conditions b, c, d, e, or f unless condition a is false.

## Output
`@example/payments` if condition a is met, otherwise follows the shared priority hierarchy for other conditions.
