---
name: CO-co05-h12
description: |
  Delegates file path evaluation to hierarchical-path-evaluation for team assignment decisions.
---

# File Path Evaluation for Team Assignment

## Purpose
Determine team ownership for a file path by reusing the prioritized hierarchical path evaluation framework.

## When to Use
When evaluating file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality based on directory structure and file attributes.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: evaluating file paths for team assignment | provides: team label]

## Verification
- Confirm that the hierarchical-path-evaluation skill's prioritized rules are applied (e.g., `payments` directories take precedence over `generated`/`models`).
- Validate that the final team assignment aligns with the shared evaluation framework for the given path.

## Constraints / Guardrails
- Evaluation order and overrides are managed by the hierarchical-path-evaluation skill.
- File extensions (e.g., `.py`) may influence team assignment but are secondary to directory-based rules in the shared skill.
- Avoid assuming default labels without explicit validation through the shared skill.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical evaluation of the file path via the shared skill.
