---
name: payments-team-determination
description: |
  Determines the team based on the presence of the "payments" directory immediately after sdk/src/ or sdk/tests/
---

# Payments Team Determination

## Purpose
Identifies the correct team for a file path based on the presence of the "payments" directory immediately after sdk/src/ or sdk/tests/.

## When to Use
- When a file path needs to be mapped to a team based on its directory structure.
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces.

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
- Confirm team assignment by checking first applicable condition in order: payments → tests → generated/v2/models → default
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments

## Constraints / Guardrails
- Conditions evaluated in order: payments → tests → generated/v2/models → default
- Multiple conditions (e.g., generated and v2) do not override first applicable condition
- Default team used only when none of specific conditions are met

## Output
A team assignment based on path structure and directory components, following prioritized conditions
