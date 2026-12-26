---
name: co-co10-h12
description: |
  Determines team ownership for paths matching condition **a** (payments directories) by delegating to the shared path-team-assignment skill.
---

# Payments Path Team Assignment

## Purpose
Assigns team ownership to files in `sdk/src/payments/` or `sdk/tests/payments/` directories using the shared path-team-assignment logic.

## When to Use
- When evaluating team ownership for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- When condition **a** (payments directory) is explicitly met before other conditions

## Inputs / Expected Context
- File path string
- Team ownership rules from `path-team-assignment`

## Workflow
[reuse skill: path-team-assignment | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment based on priority conditions]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/payments/models/refund.ts` returns @example/payments

## Constraints / Guardrails
- Only applies when condition **a** is explicitly met
- Relies on the shared path-team-assignment skill for full condition evaluation
- Does not handle paths where condition **a** is nested within other directories

## Output
- Team label: @example/payments (when condition **a** is met)
