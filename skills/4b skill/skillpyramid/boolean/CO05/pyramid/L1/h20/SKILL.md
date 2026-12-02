---
name: CO-co05-h20
description: |
  Determines the team for a file path using the payments-team-determination skill when conditions aren't met.
---

# CO-co05-h20: File Path Team Determination

## Purpose
Delegates team assignment to the payments-team-determination skill when the file path doesn't meet specific conditions.

## When to Use
- When a file path requires team determination but doesn't satisfy the payments, tests, generated, v2, models conditions.
- As a fallback for paths that don't match the prioritized conditions in the payments-team-determination skill.

## Inputs / Expected Context
- A file path relative to the sdk directory.
- The presence of specific directory components (payments, tests, generated, v2, models).
- The filename extension (e.g., .py, .ts).

## Workflow
[reuse skill: payments-team-determination | when: evaluating file path | provides: team assignment based on path structure]
1. If the payments-team-determination skill returns @example/payments, assign to that team.
2. If the skill returns @example/quality, assign to that team.
3. If the skill returns @example/sdk-tooling, assign to that team.
4. If the skill returns default, assign to @example/core.

## Verification
- Confirm the team assignment by checking the payments-team-determination skill's output.
- Validate against examples where paths have conflicting directory components (e.g., `sdk/tests/payments/v2/generated/...`).

## Constraints / Guardrails
- The payments-team-determination skill's conditions take precedence over default assignments.
- The reuse reference ensures the dedicated skill handles path analysis.

## Output
A team assignment based on the path structure, using the payments-team-determination skill for analysis.
