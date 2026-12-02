---
name: co-co10-h15
description: |
  Delegates team assignment logic to the shared path-team-assignment skill for consistent ownership determination
---

# File Team Assignment

## Purpose
Determines team ownership for files by delegating to the shared path-team-assignment skill, ensuring consistent priority-based evaluation of path patterns.

## When to Use
- For files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `payments`, `tests`, `generated`, `v2`, or `models` directories
- When files have `.py` extensions

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)
  - b: tests directory (sdk/tests/)
  - c/d/e: generated/v2/models directories (any depth)
  - f: .py files

## Workflow
1. [reuse skill: path-team-assignment | when: "path evaluation" | provides: "team ownership"]
   - Delegates path analysis to the shared team assignment logic
   - Evaluates conditions in priority order: a > b > c/d/e > f

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/orders/v2/file.py` returns @example/quality
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling
- Default to @example/core for paths like `sdk/src/orders/file.txt`

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for consistent logic
- Does not reimplement condition evaluation rules
- Preserves priority order (a > b > c/d/e > f)

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
