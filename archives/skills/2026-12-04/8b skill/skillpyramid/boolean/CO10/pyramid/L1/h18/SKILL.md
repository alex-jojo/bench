---
name: co-co10-h18
description: |
  Delegates team assignment to the shared path-team-assignment skill for paths containing generated/v2/models directories
---

# CO-co10-h18: Generated/Models Team Assignment

## Purpose
Determines team ownership for paths containing `generated`, `v2`, or `models` directories by delegating to the shared path-team-assignment skill.

## When to Use
- When a file path contains directories named `generated`, `v2`, or `models` (at any depth)
- When higher-priority conditions (payments/tests) are not met

## Inputs / Expected Context
- File path string
- Team ownership rules from path-team-assignment

## Workflow
[reuse skill: path-team-assignment | when: contains generated/v2/models directories | provides: team assignment]

## Verification
- Confirm paths like `sdk/src/orders/generated/file.py` return @example/sdk-tooling
- Validate `sdk/tests/v2/file.py` returns @example/quality if payments condition is false

## Constraints / Guardrails
- Relies on path-team-assignment's priority logic (a > b > c/d/e > f)
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/core (default) or overridden by higher-priority conditions
