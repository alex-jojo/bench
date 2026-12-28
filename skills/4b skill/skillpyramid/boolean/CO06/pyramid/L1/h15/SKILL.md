---
name: CO-co06-h15
description: |
  Determines team ownership for file paths using a reusable path-evaluation skill.
---

# Team Assignment by Path

## Purpose
Assigns teams to file paths based on directory and filename patterns using a reusable evaluation skill.

## When to Use
- When determining team ownership for file paths in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
1. [reuse skill: team-assignment-by-path | when: path evaluated | provides: team assignment]
   - This skill evaluates the path against the defined conditions in order of priority.
   - The team is determined by the first applicable condition or the default.

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
