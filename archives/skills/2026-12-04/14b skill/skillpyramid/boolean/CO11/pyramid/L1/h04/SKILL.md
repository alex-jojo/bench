---
name: CO-co11-h04
description: |
  Use priority-based rule hierarchy to map paths starting with `sdk/src/payments` or `sdk/tests/payments` to @example/payments.
---

# Priority-Based Payments Path Mapping

## Purpose
Assign file paths starting with `sdk/src/payments` or `sdk/tests/payments` to @example/payments using a priority-based rule hierarchy.

## When to Use
When evaluating file paths that begin with `sdk/src/payments` or `sdk/tests/payments`, regardless of deeper subdirectories or filename patterns.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
1. [reuse skill: priority-based-path-to-team-mapping | when: path starts with `sdk/src/payments` or `sdk/tests/payments` | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths starting with `sdk/src/payments` or `sdk/tests/payments` are consistently assigned to `@example/payments` by the shared skill, even when containing `v2`, `generated`, or `.py` components.

## Constraints / Guardrails
- Trust the shared skill's priority hierarchy to override lower conditions.
- Do not assume paths with `payments` directories require additional checks beyond the shared rule set.

## Output
Team label `@example/payments` for paths matching the priority-based rule hierarchy.
