---
name: hierarchical-path-evaluation-for-team-assignment
description: |
  Delegate team ownership determination to a shared hierarchical path evaluation framework.
---

# Hierarchical Path Evaluation for Team Assignment

## Purpose
Leverage a shared atomic skill to determine team ownership for file paths through prioritized directory and file attribute checks.

## When to Use
When assigning ownership of a file path to a team based on predefined hierarchical rules involving directory structure and file naming conventions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: evaluating file path hierarchy | provides: team ownership determination]

## Verification
- Confirm the reused skill correctly applies prioritized rules (e.g., `payments` directories override `generated`/`models`).
- Validate the final team label aligns with the shared evaluation framework.

## Constraints / Guardrails
- Ensure reuse reference remains intact and unmodified.
- Avoid assuming default labels without explicit validation through the shared skill.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the shared hierarchical evaluation of the file path.
