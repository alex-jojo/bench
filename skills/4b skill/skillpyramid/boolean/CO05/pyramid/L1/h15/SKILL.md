---
name: CO-co05-h15
description: |
  Determines the correct team for a file path based on directory structure and conditions.
---

# CO-co05-h15: File Path Team Determination

## Purpose
Identifies the correct team for a file path by evaluating directory structure and conditions, using a reusable payment directory determination skill.

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.
- When paths contain multiple directory components (e.g., tests, v2, models, generated).

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment based on payments directory]
2. If condition 1 is false, check if the path starts with `sdk/tests/`. If true, assign to `@example/quality`.
3. If conditions 1 and 2 are false, check if any directory component is `generated`, `v2`, or `models`. If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, assign to `@example/core`.

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against examples where paths have conflicting directory components (e.g., `sdk/tests/payments/v2/generated/...`).

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
