---
name: CO-co05-h14
description: |
  Determines the team for a file path by delegating to the payments-team-determination skill, which applies the prioritized path interpretation rules.
---

# CO-co05-h14: Team Determination via Reuse

## Purpose
Delegates team assignment to the payments-team-determination skill, which applies the prioritized path interpretation rules to determine the correct team.

## When to Use
- When a file path needs to be mapped to a team based on its directory structure.
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: file path in sdk/src/ or sdk/tests/ | provides: team assignment via prioritized path rules]

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against examples where paths have conflicting directory components (e.g., `sdk/tests/payments/v2/generated/...`).

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
