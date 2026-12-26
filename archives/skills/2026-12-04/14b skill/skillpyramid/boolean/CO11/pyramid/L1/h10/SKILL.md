---
name: CO-co11-h10
description: |
  SDK Test Path Validator with Local Reuse Reference
---

# SDK Test Path Validator

## Purpose
Validate team assignments for file paths under `sdk/tests/` using the priority-based mapping logic.

## When to Use
When analyzing paths starting with `sdk/tests/` to ensure they follow the strict priority hierarchy for team ownership.

## Inputs / Expected Context
- A file path string starting with `sdk/tests/`
- Contextual knowledge of directory structure and filename patterns

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path starts with sdk/tests/ | provides: team assignment based on priority hierarchy]
- Apply the shared priority-based logic to determine the correct team label for paths under `sdk/tests/`.
- Ensure `@example/sdk-tooling` is prioritized for paths containing `generated`, `v2`, or `models` directories with `.py` files.

## Verification
- Confirm paths under `sdk/tests/` no longer map to `@example/core`.
- Validate that `@example/sdk-tooling` is correctly assigned for `sdk/tests/` paths with `generated`/`v2`/`models` and `.py` files.

## Constraints / Guardrails
- This skill only wraps the shared priority logic for `sdk/tests/` paths.
- Do not manually override the shared skill's output unless explicitly required.

## Output
A validated team label (`@example/quality` or `@example/sdk-tooling`) for `sdk/tests/` paths, determined by the shared priority hierarchy.
