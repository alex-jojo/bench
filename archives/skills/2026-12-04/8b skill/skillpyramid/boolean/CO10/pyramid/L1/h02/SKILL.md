---
name: co-co10-h02
description: |
  Determines team ownership for paths containing a `v2` directory using the shared path-team-assignment logic.
---

# V2 Team Assignment

## Purpose
Assigns team ownership to files in directories containing `v2` using the shared path-team-assignment logic.

## When to Use
- When determining ownership for files in directories containing `v2` (condition d)
- When paths contain `v2` directories at any depth

## Inputs / Expected Context
- File path string
- Team ownership rules from the shared path-team-assignment logic

## Workflow
[reuse skill: path-team-assignment | when: path contains `v2` directory | provides: team assignment based on priority conditions]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/orders/v2/file.py` returns @example/quality
- Ensure `sdk/src/orders/v2/generated/file.py` returns @example/sdk-tooling

## Constraints / Guardrails
- Relies on the shared path-team-assignment logic for priority order (a > b > c/d/e)
- Does not handle nested `v2` directories or ambiguous path structures

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
