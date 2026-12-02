---
name: CO-co05-h19
description: |
  Determines the team for a file path using the payments-team-determination skill to resolve conflicts between directory components
---

# File Path Team Determination

## Purpose
Assigns a team to a file path based on directory structure using a reusable determination skill.

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.
- When paths have conflicting directory components (e.g., payments, tests, generated, v2, models).

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment for payments directory]
2. Use the determined team for the file path.

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: payments → tests → generated/v2/models → default.
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments.

## Constraints / Guardrails
- The payments-team-determination skill handles priority logic for directory components.
- Conditions are evaluated in the order: payments → tests → generated/v2/models → default.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
