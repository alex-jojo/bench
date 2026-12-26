---
name: sdk-team-assignment-pattern
description: |
  A high-level pattern for determining team assignments based on path structure and directory components within the sdk directory.
---

# SDK Team Assignment Pattern

## Purpose
This skill abstracts the common task schema of determining team assignments for files in the sdk directory based on path structure and directory components.

## When to Use
- When a file path needs to be mapped to a team based on its directory structure.
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment for payments directory]
1. If condition a is false, check if the path starts with `sdk/tests/`. If true, assign to `@example/quality`.
2. If conditions 1 and 2 are false, check if any directory component is `generated`, `v2`, or `models`. If true, assign to `@example/sdk-tooling`.
3. If none of the above conditions are met, assign to `@example/core`.

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a → b → c/d/e → default.
- Validate against examples where paths have conflicting directory components (e.g., `sdk/tests/payments/v2/generated/...`).

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
