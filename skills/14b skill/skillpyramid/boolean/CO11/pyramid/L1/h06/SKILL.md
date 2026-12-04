---
name: CO-co11-h06
description: |
  Skill: Team Assignment for Payments-Related File Paths
---

# Team Assignment for Payments-Related File Paths

## Purpose
Assign file paths to teams using the priority-based-path-to-team-mapping logic, with focus on payments directories and generated/test files.

## When to Use
When evaluating file paths in `sdk/src/payments/` or `sdk/tests/payments/` for team ownership, especially when checking for generated/test files with `.py` extensions.

## Inputs / Expected Context
- A file path string
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: evaluating file paths for team assignment | provides: team label based on priority hierarchy]

## Verification
Confirm that paths in `sdk/src/payments/` or `sdk/tests/payments/` are correctly assigned by the shared priority-based logic, with overrides for generated/test files and `.py` extensions.

## Constraints / Guardrails
- Always defer to the shared priority-based logic for team assignment.
- Do not assume `@example/payments` applies if `generated`, `v2`, or `models` are present in the path.
- Avoid hardcoding team labels; rely entirely on the shared skill's output.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared priority-based-path-to-team-mapping logic.
