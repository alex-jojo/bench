---
name: co-co10-h05
description: |
  Delegates team assignment for sdk/tests/ paths to the shared path-team-assignment skill using condition b.
---

# CO-co10-h05: Tests Path Team Assignment

## Purpose
Assigns team ownership for paths starting with `sdk/tests/` by delegating to the shared path-team-assignment skill.

## When to Use
- When determining ownership for files in `sdk/tests/` directories
- When paths start with `sdk/tests/` (condition b)
- When paths contain `.py` extensions (condition f)

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)
  - b: tests directory (sdk/tests/)
  - c/d/e: generated/v2/models directories (any depth)
  - f: .py files

## Workflow
1. [reuse skill: path-team-assignment | when: path starts with sdk/tests/ | provides: quality team assignment]
   - Triggers condition b priority logic from shared skill

## Verification
- Confirm paths like `sdk/tests/orders/file.py` return @example/quality
- Validate `sdk/tests/v2/file.py` returns @example/quality
- Ensure `sdk/tests/generated/file.py` returns @example/quality

## Constraints / Guardrails
- Delegates to shared skill for full condition priority evaluation (a > b > c/d/e > f)
- Only applies to paths starting with `sdk/tests/`
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/quality (via shared skill logic)
