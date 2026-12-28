---
name: CO-co06-h13
description: |
  Determines team ownership for file paths using path-based conditions and delegates to team-assignment-by-path skill for core logic.
---

# Team Assignment by Path (CO-co06-h13)

## Purpose
Assigns teams to file paths using a rule-based approach with delegated path analysis.

## When to Use
- When evaluating team ownership for file paths in a repository.
- When the path structure matches one of the defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
1. [reuse skill: team-assignment-by-path | when: evaluating file path | provides: team determination based on path conditions]
   - This skill evaluates the path against the defined conditions in order of priority.
   - It checks for:
     - `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
     - `sdk/tests/` (condition b)
     - `generated` directories (condition c)
     - `v2` directories (condition d)
     - `models` directories (condition e)
     - `.py` filenames (condition f)
   - The first applicable condition determines the team, with overrides for generated/v2/models.

## Verification
- Confirm the team by checking the first applicable condition in the order listed.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

## Output
- The team label based on the first applicable condition or the default.
