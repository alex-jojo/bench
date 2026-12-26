---
name: CO-co05-h11
description: |
  Determines the team for a file path by delegating to the payments-team-determination skill, which applies the path interpretation rules in order.
---

# CO-co05-h11: Team Determination via Path Rules

## Purpose
Delegates team assignment to the payments-team-determination skill, which applies the prioritized path interpretation rules.

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.
- When the file path contains conflicting directory components (e.g., generated, v2, models).

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: team assignment]
[reuse skill: payments-team-determination | when: path contains generated, v2, or models | provides: team assignment]
[reuse skill: payments-team-determination | when: none of the above | provides: default team]

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against examples where paths have conflicting directory components (e.g., sdk/tests/payments/v2/generated/...).

## Constraints / Guardrails
- Conditions are evaluated in order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
