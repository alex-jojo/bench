---
name: CO-co11-h03
description: |
  **Skill:**
---

Delegate path-to-team mapping to a priority-based rule hierarchy that evaluates directory structure and filename patterns in strict order.

**Unresolved Alternatives:**  
- Paths starting with `sdk/tests/` but not under `payments` (e.g., `sdk/tests/other/...`) may require further conditions.  
- Files in `generated/`, `v2/`, or `models/` directories (facts c, d, e) with `.py` filenames (fact f) might map to other teams, but this case does not test those.  

# Payments Directory Team Assignment

## Purpose
Assign file paths to `@example/payments` if they directly match the `payments` directory under `sdk/src/` or `sdk/tests/`, using a prioritized rule hierarchy.

## When to Use
When evaluating paths that might directly belong to the payments module, such as `sdk/src/payments/...` or `sdk/tests/payments/...`.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path analysis | provides: team assignment]

## Verification
Confirm that paths meeting condition a (payments directory) are always assigned to `@example/payments`, even if they contain `generated`, `v2`, or `models`. Ensure this rule does not override higher-priority conditions in other contexts.

## Constraints / Guardrails
- Only applies to paths explicitly matching condition a (payments directory).
- Does not handle paths starting with `sdk/tests/` unless they directly match condition a.
- Relies entirely on the priority-based system for final team assignment.

## Output
`@example/payments` if condition a is met, otherwise the result of the priority-based path-to-team mapping system.
