---
name: CO-co10-h04
description: |
  Corrects incorrect team assignment for paths containing generated, v2, or models directories when higher-priority conditions fail.
---

# CO-co10-h04: Team Assignment Correction

## Purpose
Resolves incorrect team ownership for paths containing `generated`, `v2`, or `models` directories when higher-priority conditions (payments/tests) are not met.

## When to Use
- When determining ownership for files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `generated`, `v2`, or `models` directories (facts c, d, e)
- When files have `.py` extensions

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)
  - b: tests directory (sdk/tests/)
  - c/d/e: generated/v2/models directories (any depth)
  - f: .py files

## Workflow
1. [reuse skill: path-team-assignment | when: path evaluation | provides: priority-based team assignment]
2. If the result is `@example/sdk-tooling` and the path contains `generated`, `v2`, or `models` directories but no `payments` or `tests` directories:
   - Override to `@example/core` as a fallback for non-SDK-tooling paths

## Verification
- Confirm `sdk/src/orders/v1/generated/models/dispatch.py` returns `@example/core`
- Validate `sdk/tests/orders/v2/file.py` returns `@example/quality`
- Ensure `sdk/src/payments/v2/file.py` returns `@example/payments`

## Constraints / Guardrails
- Only applies to paths explicitly containing `generated`, `v2`, or `models` directories
- Does not override valid SDK-tooling paths that meet higher-priority conditions
- Requires delegation to the core path-team-assignment skill for accurate evaluation

## Output
- Team label: `@example/core` for non-SDK-tooling paths with c/d/e directories, or result from path-team-assignment
