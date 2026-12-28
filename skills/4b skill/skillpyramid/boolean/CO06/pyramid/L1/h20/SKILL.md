---
name: co-co06-h20
description: |
  Assigns the correct team to a file path by delegating to a centralized path-based team assignment logic.
---

# CO-co06-h20

## Purpose
Assigns the correct team to a file path by delegating to a centralized path-based team assignment logic.

## When to Use
- When evaluating team ownership for a file path in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
1. [reuse skill: team-assignment-by-path | when: evaluating team ownership for a file path | provides: team assignment logic]
2. The centralized skill evaluates conditions in order (a, b, c, d, e, f) and returns the correct team label.

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
