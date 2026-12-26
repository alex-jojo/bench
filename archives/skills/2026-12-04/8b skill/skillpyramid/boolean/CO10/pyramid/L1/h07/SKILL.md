---
name: CO-co10-h07
description: |
  Delegates team assignment to the shared path-team-assignment skill when paths match condition a (payments directory in sdk/src or sdk/tests)
---

# CO-co10-h07: Payments Team Assignment

## Purpose
Determines team ownership for paths matching the payments directory pattern (sdk/src/payments/ or sdk/tests/payments/) by delegating to a shared reusable skill.

## When to Use
- When evaluating paths that start with `sdk/src/payments/` or `sdk/tests/payments/`
- When the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/`

## Inputs / Expected Context
- File path string
- The shared path-team-assignment skill for condition evaluation

## Workflow
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - [reuse skill: path-team-assignment | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team assignment]
   - This ensures condition a takes precedence over other conditions (c/d/e) and correctly maps to @example/payments

## Verification
- Confirm paths like `sdk/tests/payments/v2/file.py` return @example/payments
- Validate that deeper directories like `v2`, `models`, or `generated` do not override the payments team assignment

## Constraints / Guardrails
- Only applies to paths matching the exact payments directory pattern
- Relies on the shared path-team-assignment skill for condition prioritization
- Does not handle paths with nested payments directories

## Output
- Team label: @example/payments (when condition a is met)
