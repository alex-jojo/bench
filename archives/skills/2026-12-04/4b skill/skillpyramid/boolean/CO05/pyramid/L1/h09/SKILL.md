---
name: CO-co05-h09
description: |
  Determines team assignment based on file path structure using prioritized conditions
---

# Payments Team Determination

## Purpose
Identifies the correct team for a file path based on directory structure and prioritized conditions.

## When to Use
- When a file path needs to be mapped to a team based on its directory structure.
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- Filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: determining team based on path | provides: team assignment]

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments.

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on path structure and directory components, following prioritized conditions
