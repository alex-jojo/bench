---
name: CO-co11-h15
description: |
  **Skill:**
---

Delegate path-to-team mapping for generated/v2/models paths to a prioritized rule hierarchy.

# Generated Path-to-Team Mapping

## Purpose
Determine team ownership for file paths containing `generated`, `v2`, or `models` directories by reusing a prioritized rule hierarchy that respects higher-priority conditions like `payments` directories or `sdk/tests/` prefixes.

## When to Use
When analyzing file paths that include `generated`, `v2`, or `models` directories at any depth (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`).

## Inputs / Expected Context
- A file path string containing `generated`, `v2`, or `models` directory components
- Knowledge of directory structure components (`payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`)

## Workflow
[reuse skill: priority-based-path-to-team-mapping | when: path contains generated/v2/models | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths with `generated`/`v2`/`models` are assigned to `@example/core` only if no higher-priority conditions (like `payments` directory or `sdk/tests/` prefix) override them per the shared rule hierarchy.

## Constraints / Guardrails
- Do not assume `generated`/`v2`/`models` paths default to `@example/core` without checking higher-priority conditions
- Ensure the shared skill's priority order (a > b > c/d/e > f) is respected

## Output
A team label (`@example/core` or another team) determined by the shared priority-based rule hierarchy.
