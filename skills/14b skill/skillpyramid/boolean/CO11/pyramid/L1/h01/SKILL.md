---
name: CO-co11-h01
description: |
  Trigger priority-based path evaluation for payments directories to assign to @example/payments.
---

# Payments Path-to-Team Mapping

## Purpose
Delegate team assignment for file paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to the shared priority-based mapping logic.

## When to Use
When evaluating file paths that start with `sdk/src/payments/` or `sdk/tests/payments/`, regardless of other directory components.

## Inputs / Expected Context
- File path string
- Directory structure knowledge (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` trigger the shared priority-based logic, which ensures assignment to `@example/payments` when condition a is met.

## Constraints / Guardrails
- Only triggers the shared logic for paths explicitly starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Relies entirely on the shared skill's priority hierarchy for final team assignment

## Output
Team label (`@example/payments` or others) determined by the shared priority-based-path-to-team-mapping skill.
