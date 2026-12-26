---
name: CO-co07-h01
description: |
  Determine team ownership for payments module files using shared path rules
---

# Payments Module Team Assignment

## Purpose
Delegate file ownership determination for `payments` module paths to a shared atomic rule, ensuring consistent team assignment for SDK source and test files.

## When to Use
When evaluating file ownership for paths that start with `sdk/src/payments/` or `sdk/tests/payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment @example/payments]

## Verification
Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and that the shared rule returns `@example/payments` without evaluation of other conditions.

## Constraints / Guardrails
- Only applies to paths with `payments` as the immediate directory after `sdk/src/` or `sdk/tests/`
- Explicitly ignores generated files, versioned directories, and model files
- Does not override the shared rule's unconditional assignment

## Output
Team label `@example/payments` for qualifying paths
