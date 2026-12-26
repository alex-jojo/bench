---
name: condition-to-team-mapping
description: |
  Determines the team ownership for a file path based on directory structure and filename using a prioritized set of conditions.
---

# Condition to Team Mapping

## Purpose
Assigns the correct team to a file based on its path structure using a prioritized evaluation of conditions.

## When to Use
When determining team ownership for files in the SDK repository, especially for paths under `sdk/src/`, `sdk/tests/`, or generated directories.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`)
- The filename (e.g., `refund_codec.py`)

## Workflow
1. **Check Condition a**: If the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (regardless of deeper directories), assign to `@example/quality`.
3. **Check Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Verification
- Validate against known examples (e.g., `sdk/tests/payments/v1/custom/models/refund.test.ts` should map to `@example/quality`).
- Confirm that conditions are evaluated in order of priority (a > b > c/d/e).

## Constraints / Guardrails
- Conditions are evaluated in strict order: a → b → c/d/e.
- The filename suffix (e.g., `.py`, `.ts`) is only relevant for condition b (`.py` files under `sdk/tests/`).
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions, not overlapping with `payments`.

## Output
- The team name (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the path structure.
