---
name: CO-co05-h05
description: |
  Skill: Path-based Team Assignment for SDK Files using Hierarchical Evaluation
---

# Path-based Team Assignment for SDK Files

## Purpose
Determine team ownership for SDK files by delegating hierarchical path analysis to the `hierarchical-path-evaluation` framework, which prioritizes directory structure and file attributes.

## When to Use
When evaluating SDK file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality based on directory hierarchy and file attributes.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Contextual knowledge of directory structure and file naming conventions

## Workflow
1. **Delegate Evaluation**: Use the `hierarchical-path-evaluation` skill to analyze the file path according to prioritized directory rules.
2. **Apply Results**: Accept the team label returned by the `hierarchical-path-evaluation` framework as the final assignment for the file.

## Verification
- Confirm that the `hierarchical-path-evaluation` skill is correctly invoked for all file paths.
- Validate that the returned team label aligns with the prioritized rules (e.g., `payments` directories override `generated`/`models`).

## Constraints / Guardrails
- Ensure the `hierarchical-path-evaluation` skill is the sole determinant of team assignment.
- Avoid overriding its output with local logic or assumptions.

[reuse skill: hierarchical-path-evaluation | when: evaluating SDK file paths | provides: team ownership determination based on hierarchical path analysis]
