---
name: CO-co05-h16
description: |
  Determines the correct team for a file path by delegating to the payments-team-determination skill.
---

# CO-co05-h16: Team Determination via Reuse

## Purpose
Delegates file path analysis to the payments-team-determination skill to determine the correct team based on directory structure rules.

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.
- When the path structure requires evaluating conditions related to payments, tests, generated, v2, or models directories.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: team assignment via path interpretation rules]

## Verification
Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default. Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments.

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
