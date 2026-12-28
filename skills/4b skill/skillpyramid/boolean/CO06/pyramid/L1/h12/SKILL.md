---
name: CO-co06-h12
description: |
  Delegates team assignment for paths containing `v2` directories to the path-based team-assignment-by-path skill.
---

# CO-co06-h12: V2 Path Team Assignment

## Purpose
Delegates team assignment for paths containing `v2` directories to the path-based team-assignment-by-path skill.

## When to Use
- When evaluating team ownership for a file path with a `v2` directory component.
- When the path structure matches the `v2` condition in the team assignment rules.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: path contains `v2` directory | provides: team assignment based on path conditions]

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
