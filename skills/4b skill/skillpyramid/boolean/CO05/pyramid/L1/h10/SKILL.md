---
name: CO-co05-h10
description: |
  Determines team assignment for file paths using prioritized directory analysis
---

# Payments Team Determination for CO-co05-h10

## Purpose
Applies prioritized directory analysis to determine the correct team for file paths in the sdk/tests/ namespace.

## When to Use
- When resolving team assignments for files in the sdk/tests/ namespace
- When path analysis requires prioritized conditions (payments, tests, generated, v2, models)

## Inputs / Expected Context
- A file path relative to the sdk directory
- The presence of specific directory components (payments, tests, generated, v2, models)
- Filename extension (e.g., .py, .ts)

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment]
2. If condition 1 is false, check if path starts with `sdk/tests/` → assign to @example/quality
3. If conditions 1 and 2 fail, check for generated, v2, or models in any directory → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Verification
- Confirm team assignment by checking first applicable condition in order: payments → tests → generated/v2/models → default
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments

## Constraints / Guardrails
- Conditions evaluated in order: payments → tests → generated/v2/models → default
- Multiple conditions (e.g., generated and v2) do not override first applicable condition
- Default team used only when none of specific conditions are met

## Output
A team assignment based on path structure and directory components, following prioritized conditions
