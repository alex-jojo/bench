---
name: co-co10-h19
description: |
  Delegates team assignment to the shared path-team-assignment skill using priority conditions a > b > c/d/e.
---

# Path Team Assignment Delegation

## Purpose
Determines team ownership by delegating to the shared path-team-assignment skill, which evaluates priority conditions (a > b > c/d/e) for consistent team assignment.

## When to Use
- When paths contain `generated`, `v2`, or `models` directories (at any depth)
- When delegating team assignment logic to the shared path-team-assignment skill

## Inputs / Expected Context
- File path string
- Team ownership rules from the shared path-team-assignment skill

## Workflow
[reuse skill: path-team-assignment | when: path contains generated/v2/models | provides: priority-based team assignment]

## Verification
- Confirm paths like `sdk/src/payments/v2/generated/file.py` return @example/payments via shared logic
- Validate `sdk/tests/orders/models/file.py` returns @example/quality via shared logic
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling via shared logic

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for priority condition evaluation
- Does not reimplement condition checks; delegates entirely to the shared skill
- Assumes the shared skill correctly handles all priority order and edge cases

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
