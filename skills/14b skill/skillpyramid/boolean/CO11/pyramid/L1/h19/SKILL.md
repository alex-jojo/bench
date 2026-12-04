---
name: CO-co11-h19
description: |
  Use the priority-based path-to-team mapping skill to determine ownership for paths starting with `sdk/src/` that do not have `payments` as the immediate subdirectory. If the default label `@example/quality` is assigned, further investigation is required.
---

# SDK Src Non-Payments Path Mapping

## Purpose
Delegate team assignment for file paths in `sdk/src/` that do not directly reference the `payments` module, using a shared priority-based evaluation system.

## When to Use
When analyzing file paths in `sdk/src/` that do not have `payments` as the immediate subdirectory.

## Inputs / Expected Context
- A file path string starting with `sdk/src/`
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
1. **Check path scope**: Confirm the file path starts with `sdk/src/` and the immediate subdirectory is not `payments`.
2. **Delegate to shared logic**: [reuse skill: priority-based-path-to-team-mapping | when: path analysis | provides: team assignment]
3. **Handle default case**: If the result is `@example/quality`, initiate further investigation as no verified mapping exists for this scenario.

## Verification
Ensure paths in `sdk/src/` without `payments` as the immediate subdirectory are evaluated via the shared priority-based logic. Confirm that `@example/quality` assignments trigger the required investigation workflow.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/` and not directly under `payments`.
- Relies entirely on the shared priority-based logic for team assignment.
- `@example/quality` results must trigger manual verification as per the shared skill's constraints.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) based on the shared priority hierarchy, with special handling for `@example/quality` cases.
