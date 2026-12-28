---
name: CO-co06-h04
description: |
  Determines team ownership based on file path conditions using the team-assignment-by-path skill.
---

# Team Assignment by Path

## Purpose
Determines the team for a file path based on specific directory and filename patterns.

## When to Use
- When evaluating team ownership for a file path in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: when evaluating team ownership for a file path | provides: team assignment]

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
