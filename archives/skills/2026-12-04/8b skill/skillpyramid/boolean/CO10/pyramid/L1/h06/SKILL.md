---
name: co-co10-h06
description: |
  Delegates team assignment logic to the shared path-team-assignment skill, which handles v2 directory priority rules.
---

# CO-co10-h06 Team Assignment

## Purpose
Determines team ownership for files containing `v2` directories by delegating to the shared path-team-assignment skill.

## When to Use
- When paths contain `v2` directories at any depth
- When team assignment requires checking directory components

## Inputs / Expected Context
- File path string
- The shared path-team-assignment skill for condition evaluation

## Workflow
[reuse skill: path-team-assignment | when: path contains v2 directory | provides: team assignment]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/sdk-tooling
- Validate `sdk/tests/v2/orders/file.py` returns @example/sdk-tooling

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for priority logic
- Does not handle nested `v2` directories or ambiguous path structures

## Output
- Team label: @example/sdk-tooling (when v2 directory is present)
