---
name: CO-co11-h17
description: |
  Use priority-based path analysis to map file paths to team labels.
---

# Priority-Based Path-to-Team Mapping Delegate

## Purpose
Delegate file path-to-team mapping to a shared priority-based evaluation system that handles directory structure and filename patterns.

## When to Use
When determining team ownership for files in `sdk/` directories, especially those involving `generated`, `v2`, `models`, or `.py` extensions.

## Inputs / Expected Context
- A file path string
- Contextual knowledge of directory structure and filename conventions

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: file path analysis | provides: team label based on priority hierarchy]

## Verification
Confirm that the shared skill correctly assigns:
- `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
- `sdk/tests/` paths with `generated`/`v2`/`models` and `.py` → `@example/sdk-tooling`
- Any `generated`/`v2`/`models` directories (without `sdk/tests/` prefix) → `@example/core`
- All other paths → `@example/quality`

## Constraints / Guardrails
- Trust the shared skill's priority hierarchy (a > b > c/d/e > f) for accurate mapping
- Avoid overriding the shared logic with local assumptions about file types or directories

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared priority-based evaluation.
