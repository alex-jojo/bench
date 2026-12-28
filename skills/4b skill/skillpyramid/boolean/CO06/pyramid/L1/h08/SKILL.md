---
name: CO-co06-h08
description: |
  Determines team assignment by delegating to the path-conditioning skill for automated team determination.
---

# Team Assignment for Models Directory

## Purpose
Delegates team assignment logic to a centralized path-conditioning skill for consistent team determination.

## When to Use
- When evaluating team ownership for files in the `models` directory.
- When path conditions need to be evaluated according to prioritized rules.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: evaluating models directory paths | provides: path-conditioned team assignment]

## Verification
- Confirm team assignment by checking the first applicable condition in the prioritized path evaluation.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Delegation follows the prioritized condition order: a > b > c > d > e > f.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
