---
name: CO-co10-h11
description: |
  Delegates team assignment to the shared path-team-assignment skill for paths containing 'generated' directories.
---

# CO-co10-h11

## Purpose
Delegates team assignment to the shared path-team-assignment skill for paths containing 'generated' directories.

## When to Use
- When determining ownership for files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `generated` directories

## Inputs / Expected Context
- File path string

## Workflow
[reuse skill: path-team-assignment | when: path contains 'generated' directory | provides: team assignment]

## Verification
- Confirm paths like `sdk/src/orders/v2/generated/file.py` return @example/sdk-tooling

## Constraints / Guardrails
- Delegates to the shared path-team-assignment skill for consistent team assignment logic

## Output
- Team label: @example/sdk-tooling (if generated is present) or as determined by the shared skill
