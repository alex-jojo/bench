---
name: CO-co06-h10
description: |
  Delegates team assignment based on file path conditions to a reusable skill.
---

# Team Assignment by Path (CO-co06-h10)

## Purpose
Delegates team assignment based on file path conditions to a reusable skill.

## When to Use
- When determining team ownership for a file path in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: evaluating team ownership for a file path | provides: determines the team based on path conditions]

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
