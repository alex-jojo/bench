---
name: co-co10-h14
description: |
  Determines team ownership for paths starting with `sdk/tests/` by delegating to the shared path-team-assignment logic.
---

# Team Assignment for Test Paths

## Purpose
Assigns team ownership to files in `sdk/tests/` directories using the shared path-team-assignment logic.

## When to Use
- When evaluating ownership for files in `sdk/tests/` directories
- When paths contain nested directories like `payments`, `v2`, or `models`

## Inputs / Expected Context
- File path string
- Team ownership rules from the shared path-team-assignment skill

## Workflow
1. [reuse skill: path-team-assignment | when: path starts with `sdk/tests/` | provides: team assignment]
   - This delegates to the shared logic which prioritizes:
     - a) `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
     - b) `sdk/tests/` → @example/quality
     - c/d/e) `generated`, `v2`, or `models` directories → @example/sdk-tooling
     - f) `.py` files (if no higher-priority conditions apply) → @example/sdk-tooling
   - Default: @example/core for unclassified paths

## Verification
- Confirm `sdk/tests/payments/v1/file.py` returns @example/payments
- Validate `sdk/tests/models/test_utils.py` returns @example/sdk-tooling
- Ensure `sdk/tests/orders/file.txt` defaults to @example/core

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for consistent priority logic
- Does not handle nested `payments` directories or ambiguous path structures
- Requires the shared skill to be available in the skill library

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
