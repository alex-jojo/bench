---
name: co-co05-h09
description: |
  Delegates to hierarchical path evaluation for test paths containing generated/v2 directories, triggering team assignment via shared logic.
---

# Test Path Evaluation with Generated/V2 Directories

## Purpose
Trigger hierarchical path evaluation for test paths containing both `generated` and `v2` directories, allowing the shared logic to determine the final team assignment.

## When to Use
When a file path starts with `sdk/tests/` and contains both `generated` and `v2` directories at any depth (e.g., `sdk/tests/orders/v2/generated/...`).

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/orders/v2/generated/refund.py`)
- Access to the `hierarchical-path-evaluation` skill

## Workflow
[reuse skill: hierarchical-path-evaluation | when: path starts with sdk/tests/ and contains generated/v2 directories | provides: team ownership determination]

## Verification
- Confirm the reused skill correctly identifies the team label (e.g., `@example/sdk-tooling` for paths like `sdk/tests/orders/v2/generated/...`)
- Validate that the shared logic properly prioritizes `payments` directories over `generated`/`v2` in test paths

## Constraints / Guardrails
- Only applies to paths explicitly containing both `generated` and `v2` directories
- Relies on the shared skill's prioritization of `payments` directories over `generated`/`v2` in test paths

## Output
Team label determined by the `hierarchical-path-evaluation` skill, typically `@example/sdk-tooling` for paths containing `generated`/`v2` in test directories
