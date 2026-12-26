---
name: CO-co05-h13
description: |
  Determines the team based on the file path structure, using the payments-team-determination skill for priority checks.
---

# Payments Team Determination for Test Files

## Purpose
Identifies the correct team for test files by first checking the payments directory structure and then applying standard test path rules.

## When to Use
- When resolving team assignments for files in the sdk/tests/ namespace.
- When the path may contain conflicting directory components like payments, v2, or models.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .ts, .py).

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: team determination based on payments directory]
   - If the skill returns @example/payments, assign that team.
2. If the above step fails, check if the path starts with `sdk/tests/`. If true, assign to `@example/quality`.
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
