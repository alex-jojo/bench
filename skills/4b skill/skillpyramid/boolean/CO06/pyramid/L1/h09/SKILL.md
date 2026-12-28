---
name: CO-co06-h09
description: |
  Determines team assignment based on file path conditions using a shared utility skill.
---

# File Path Team Assignment

## Purpose
Assigns teams to files based on path conditions using a shared utility skill for team determination.

## When to Use
- When determining team ownership for a file path.
- When the path structure matches defined conditions.

## Inputs / Expected Context
- A file path relative to the repository root.
- The team labels: @example/payments, @example/quality, @example/sdk-tooling, @example/core.

## Workflow
1. [reuse skill: team-assignment-by-path | when: path evaluation | provides: team determination]
2. Use the result from the shared skill to assign the team label.

## Verification
- Confirm the team by checking the output of the shared skill.
- Validate against the repository's directory structure and filename conventions.

## Constraints / Guardrails
- The shared skill handles all condition checks in priority order.
- Conditions are evaluated as defined in the shared skill.
- The default applies only when no conditions are met.

## Output
- The team label determined by the shared skill's conditions.
