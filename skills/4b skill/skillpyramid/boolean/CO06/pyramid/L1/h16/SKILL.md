---
name: CO-co06-h16
description: |
  Determines team ownership for file paths using the team-assignment-by-path skill.
---

# Team Assignment Logic

## Purpose
Determines the team for a file path by delegating to the team-assignment-by-path skill.

## When to Use
- When evaluating team ownership for file paths in a repository.
- When path structure matches defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
[reuse skill: team-assignment-by-path | when: evaluating team ownership | provides: path-based team determination]

## Verification
Confirm the team by checking the first applicable condition in the team-assignment-by-path skill's order. Validate against repository structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- generated, v2, and models directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
The team label based on the first applicable condition or the default.
