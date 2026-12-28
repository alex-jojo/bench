---
name: CO-co06-h05
description: |
  Delegates team assignment based on file path conditions to a reusable logic skill.
---

# Team Assignment by Path (CO-co06-h05)

## Purpose
Delegates team assignment based on file path conditions to a reusable logic skill.

## When to Use
- When determining team ownership for a file path in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
1. [reuse skill: team-assignment-by-path | when: path contains v2 directory | provides: team assignment]
   - This delegates the team determination logic to the reusable skill, which evaluates conditions in order.

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
