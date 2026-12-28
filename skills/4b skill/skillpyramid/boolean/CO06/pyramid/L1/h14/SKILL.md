---
name: CO-co06-h14
description: |
  Determines team assignment for file paths using a reusable path-evaluation skill.
---

# CO-co06-h14: Team Assignment by Path

## Purpose
Delegates team assignment logic to a standardized path-evaluation skill.

## When to Use
- When resolving team ownership for file paths in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: evaluating file path conditions | provides: team assignment based on path structure]

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
