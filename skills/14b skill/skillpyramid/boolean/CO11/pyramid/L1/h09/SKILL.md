---
name: CO-co11-h09
description: |
  Delegates path-to-team mapping to a shared priority-based evaluation system.
---

# SDK-Tooling Path Assignment via Priority-Based Evaluation

## Purpose
Assign `@example/sdk-tooling` to paths that match the priority-based rule hierarchy when evaluating file paths.

## When to Use
When a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` directories at any depth **and** ends with `.py`.

## Inputs / Expected Context
- A file path string
- Automatic evaluation by the shared priority-based path-to-team mapping system

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path starts with `sdk/tests/` and contains `generated`/`v2`/`models` with `.py` file | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths matching the `sdk/tests/` prefix with `generated`/`v2`/`models` and `.py` files are assigned to `@example/sdk-tooling` through the shared priority evaluation system.

## Constraints / Guardrails
- Rely entirely on the shared priority-based system for team assignment
- Do not override the strict evaluation order (a > b > c/d/e > f)
- Only apply this skill when the shared system would return `@example/sdk-tooling`

## Output
Team label (`@example/sdk-tooling`) when the shared priority-based system evaluates the path accordingly
