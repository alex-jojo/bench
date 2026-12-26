---
name: co-co10-h20
description: |
  Assigns team ownership for paths matching condition a (payments directories) by reusing the shared path-team-assignment skill.
---

# Team Assignment for Payments Directories

## Purpose
Assigns team ownership to files in `sdk/src/payments/` or `sdk/tests/payments/` directories by delegating to the shared path-team-assignment skill.

## When to Use
- When determining ownership for files in `sdk/src/payments/` or `sdk/tests/payments/`
- When paths contain `payments` directories at the root of `sdk/src/` or `sdk/tests/`

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)

## Workflow
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true → [reuse skill: path-team-assignment | when: condition a | provides: team assignment]
2. Default → @example/core (handled by shared skill)

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Ensure `sdk/tests/payments/orders/file.ts` returns @example/payments

## Constraints / Guardrails
- Only applies to top-level `payments` directories in `sdk/src/` or `sdk/tests/`
- Delegates to shared skill for full condition evaluation
- Does not handle nested `payments` directories

## Output
- Team label: @example/payments (via shared skill)
