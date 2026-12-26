---
name: CO-co10-h16
description: |
  Determines team ownership for test files using the shared path-team-assignment logic with priority condition b (tests directory) overriding payments module detection.
---

# Test File Team Assignment

## Purpose
Assigns team ownership to test files using the shared path evaluation logic with prioritized condition checks.

## When to Use
- For files in `sdk/tests/` directories
- When paths contain `payments`, `v2`, `models`, or `generated` directories
- For files with `.test.ts` or `.test.py` extensions

## Inputs / Expected Context
- File path string
- Team ownership rules from path-team-assignment

## Workflow
[reuse skill: path-team-assignment | when: "test file path" | provides: "team ownership based on path patterns"]

## Verification
- Confirm `sdk/tests/payments/v2/custom/models/refund.test.ts` returns @example/quality
- Validate `sdk/tests/orders/v2/file.test.py` returns @example/quality
- Ensure `sdk/tests/generated/file.test.ts` returns @example/sdk-tooling

## Constraints / Guardrails
- Relies on shared path-team-assignment logic for condition priority (b > a > c/d/e)
- .test files only trigger team assignment if no higher-priority conditions apply
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/quality (for test files), @example/sdk-tooling (for generated/v2/models), or @example/core
