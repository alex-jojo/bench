---
name: CO-co05-h11
description: |
  Path Interpretation for Team Assignment using hierarchical evaluation
---

# Path Interpretation for Team Assignment

## Purpose
Determine team ownership for a file path by reusing the prioritized hierarchical evaluation framework defined in `hierarchical-path-evaluation`.

## When to Use
When evaluating file paths to assign ownership to teams like @example/payments, @example/sdk-tooling, @example/core, or @example/quality based on directory structure and file attributes.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Knowledge of directory structure and file naming conventions

## Workflow
[reuse skill: hierarchical-path-evaluation | when: evaluating file path ownership | provides: team label based on hierarchical rules]

## Verification
- Confirm that the first-matching condition from `hierarchical-path-evaluation` is applied (e.g., `payments` directories take precedence over `generated`/`models`).
- Validate that the final team assignment aligns with the prioritized rules for the given path.

## Constraints / Guardrails
- Conditions must be evaluated in strict order as defined by `hierarchical-path-evaluation`.
- File extensions (e.g., `.py`) may influence team assignment but are secondary to directory-based rules.
- Avoid assuming default labels without explicit rule validation from the shared skill.

## Output
A team label (`@example/payments`, `@example/sdk-tooling`, `@example/core`, or `@example/quality`) determined by the hierarchical evaluation of the file path through the shared `hierarchical-path-evaluation` skill.
