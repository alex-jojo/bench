---
name: CO-co05-h05
description: |
  Determines the team for file paths based on directory structure using a reusable team determination skill.
---

# CO-co05-h05: Team Determination by Path Structure

## Purpose
Identifies the correct team for a file path based on its directory structure, delegating to a reusable skill for consistent logic.

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.
- When paths have conflicting directory components (e.g., `sdk/tests/payments/`).

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: team assignment based on payments directory]
If the payments-team-determination skill returns `@example/payments`, assign that team.
If the payments-team-determination skill returns `@example/sdk-tooling`, assign that team.
If the payments-team-determination skill returns `@example/core` or `@example/quality`, assign that team.
If no specific condition is met, default to `@example/core`.

## Verification
- Confirm the team assignment by checking the first applicable condition in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- Validate against examples where paths have conflicting directory components (e.g., `sdk/tests/payments/v2/generated/...`).

## Constraints / Guardrails
- Conditions are evaluated in the order: a (payments), b (tests), c/d/e (generated/v2/models), and default.
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team is used only when none of the specific conditions are met.

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions.
