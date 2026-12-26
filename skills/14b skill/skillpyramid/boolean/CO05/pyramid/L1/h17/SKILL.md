---
name: CO-co05-h17
description: |
  Apply hierarchical path evaluation for payments-specific team assignment
---

# Payments Path Evaluation

## Purpose
Delegate to hierarchical-path-evaluation to determine team ownership for files in `sdk/src/payments/` or `sdk/tests/payments/` using prioritized directory analysis.

## When to Use
When evaluating file paths that start with `sdk/src/payments/` or `sdk/tests/payments/`, regardless of nested directories like `generated` or `models`.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v1/generated/models/refund.test.ts`)
- The `hierarchical-path-evaluation` skill must be available for reuse

## Workflow
1. [reuse skill: hierarchical-path-evaluation | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment based on prioritized directory checks]

## Verification
- Validate that paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments` through the shared evaluation logic
- Confirm the shared skill correctly overrides nested `generated`/`models` directories and test file attributes

## Constraints / Guardrails
- Only applies to paths explicitly starting with `payments` directories
- Does not handle edge cases where files in `payments` directories are unrelated to payments logic

## Output
Team label `@example/payments` for any file path starting with `sdk/src/payments/` or `sdk/tests/payments/`, determined by the hierarchical-path-evaluation skill
