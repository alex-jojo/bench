---
name: CO-co05-h07
description: |
  Determines the team for file paths using a reusable payments directory check
---

# CO-co05-h07: Payments Team Determination

## Purpose
Identifies the correct team for a file path based on directory structure using a reusable skill

## When to Use
- When resolving team assignments for files in the sdk/src/ or sdk/tests/ namespaces
- When path analysis requires prioritizing payments directory checks

## Inputs / Expected Context
- A file path relative to the sdk directory
- Presence of specific directory components (payments, tests, generated, v2, models)
- Filename extension (e.g., .py, .ts)

## Workflow
1. [reuse skill: payments-team-determination | when: path starts with sdk/src/ or sdk/tests/ | provides: payments directory check]
2. If condition 1 fails, check if path starts with sdk/tests/ → assign to @example/quality
3. If conditions 1 and 2 fail, check for generated, v2, or models in any directory → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Verification
- Confirm team assignment by checking the first applicable condition in the order: payments → tests → generated/v2/models → default
- Validate against paths like sdk/src/payments/v2/custom/models/... which should map to @example/payments

## Constraints / Guardrails
- Conditions are evaluated in the order: payments → tests → generated/v2/models → default
- The presence of multiple conditions (e.g., generated and v2) does not override the first applicable condition
- The default team is used only when none of the specific conditions are met

## Output
A team assignment based on the path structure and directory components, following the prioritized conditions
