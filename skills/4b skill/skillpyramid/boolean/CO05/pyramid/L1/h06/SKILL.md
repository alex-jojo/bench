---
name: CO-co05-h06
description: |
  Determines the team for file paths in the sdk/tests/payments/ directory using a reusable team determination skill.
---

# CO-co05-h06: Payments Team Determination

## Purpose
Delegates team assignment for file paths in the sdk/tests/payments/ directory to a reusable team determination skill.

## When to Use
- When resolving team assignments for files in the sdk/tests/payments/ directory.
- When the file path satisfies condition a (payments directory after sdk/tests/).

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment for payments directory]
2. If condition 1 fails, check if path starts with sdk/tests/ → assign to @example/quality
3. If conditions 1 and 2 fail, check for generated, v2, or models in any directory → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against paths like sdk/tests/payments/v2/custom/models/... which should map to @example/payments

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
