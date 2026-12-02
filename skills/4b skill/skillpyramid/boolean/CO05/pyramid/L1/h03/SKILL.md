---
name: CO-co05-h03
description: |
  Determines the team based on the path structure using a shared payment directory check.
---

# CO-co05-h03: Path-Based Team Determination

## Purpose
Identifies the correct team for a file path by delegating to a shared payment directory check skill.

## When to Use
- When a file path needs to be mapped to a team based on its directory structure.
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: team assignment based on payments directory check]

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: payments → tests → generated/v2/models → default.
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments.

## Constraints / Guardrails
- Conditions are evaluated in order: payments → tests → generated/v2/models → default.
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on path structure and directory components, following the prioritized conditions.
