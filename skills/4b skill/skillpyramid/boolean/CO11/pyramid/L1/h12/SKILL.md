---
name: CO-co11-h12
description: |
  Determines the correct team for a file path by delegating to a reusable path evaluation skill.
---

# Determine Team for Test Files

## Purpose
Identify the correct team for test files based on path conditions using a reusable evaluation skill.

## When to Use
- When assigning teams to test files
- When needing to delegate path-based team determination
- When the file path meets multiple conditions

## Inputs / Expected Context
- File path string (e.g., `sdk/tests/payments/v2/generated/models/refund.test.ts`)
- Reusable path evaluation skill

## Workflow
[reuse skill: determine-team-by-path-conditions | when: file path | provides: team assignment]

## Verification
- Confirm the team label matches the first true condition in the ordered evaluation
- Validate that conditions are checked in the specified order (a → b → c → d → e)
- Ensure the team label is one of the allowed options

## Constraints / Guardrails
- The file path must be a valid string
- Conditions must be evaluated in the specified order
- The team label must be one of the allowed options

## Output
The correct team label for the file path based on the first true condition in the ordered evaluation rules.
