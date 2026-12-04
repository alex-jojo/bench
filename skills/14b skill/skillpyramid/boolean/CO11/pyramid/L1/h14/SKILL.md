---
name: CO-co11-h14
description: |
  Delegates path-to-team mapping for payments directories to a shared priority-based hierarchy.
---

# Payments Directory Path-to-Team Mapping

## Purpose
Assign file paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to the correct team using a prioritized evaluation hierarchy.

## When to Use
When evaluating file paths that begin with `sdk/src/payments/` or `sdk/tests/payments/` to determine team ownership.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths meeting condition a (payments directory) are always assigned to `@example/payments`, even if they contain `generated`, `v2`, or `models` directories. Validate that the shared hierarchy correctly overrides lower-priority conditions.

## Constraints / Guardrails
- Rely entirely on the shared priority hierarchy for decision-making
- Do not implement local logic for condition a evaluation
- Ensure paths with `generated`/`v2`/`models` nested under payments directories still map to `@example/payments`

## Output
Team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared priority-based hierarchy.
