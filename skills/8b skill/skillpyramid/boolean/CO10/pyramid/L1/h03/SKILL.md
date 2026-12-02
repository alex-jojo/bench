---
name: co-co10-h03
description: |
  Assigns team ownership for paths matching condition a (sdk/tests/payments/) by reusing the shared path-team-assignment logic.
---

# Team Assignment for Payments Paths

## Purpose
Determines team ownership for paths that match condition **a** (sdk/tests/payments/) by reusing the shared path-team-assignment logic.

## When to Use
- When evaluating paths that start with `sdk/tests/payments/`
- When the priority condition **a** applies before other conditions

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)
  - b: tests directory (sdk/tests/)
  - c/d/e: generated/v2/models directories (any depth)
  - f: .py files

## Workflow
1. [reuse skill: path-team-assignment | when: path starts with sdk/tests/payments/ | provides: payments team assignment]
   - This delegates to the shared priority logic that ensures condition **a** takes precedence over other conditions

## Verification
- Confirm paths like `sdk/tests/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/payments/orders/file.py` returns @example/payments

## Constraints / Guardrails
- Only applies to paths matching condition **a**
- Relies on the shared priority order (a > b > c/d/e > f)
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/payments
