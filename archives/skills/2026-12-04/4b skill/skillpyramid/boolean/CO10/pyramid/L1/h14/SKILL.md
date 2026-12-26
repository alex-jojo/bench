---
name: CO-co10-h14
description: |
  Determines the team based on the file path, prioritizing the "payments" directory under `sdk/src/` before checking the `sdk/tests/` prefix.
---

# Team Determination for File Paths

## Purpose
Identifies the correct team for a file path by first checking for the `payments` directory under `sdk/src/` and then evaluating the `sdk/tests/` prefix.

## When to Use
- When the file path starts with `sdk/src/payments/` (uses `payments-directory-check`).
- When the file path starts with `sdk/tests/` (maps to `@example/sdk-tooling`).
- Otherwise, defaults to `@example/core`.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`, `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team determination for `@example/payments`]
2. If the above condition is false, check if the path starts with `sdk/tests/`.
3. If true, assign the team to `@example/sdk-tooling`.
4. If none of the conditions are met, default to `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` and uses `payments-directory-check`.
- Validate that `sdk/tests/` paths are correctly mapped to `@example/sdk-tooling`.
- Ensure the default team (`@example/core`) is only used when no conditions are met.

## Constraints / Guardrails
- The `payments-directory-check` is evaluated first in the hierarchy.
- The `sdk/tests/` condition is only applied if the `payments` directory check fails.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination.

## Output
The team is assigned based on the file path: `@example/payments` if starting with `sdk/src/payments/`, `@example/sdk-tooling` if starting with `sdk/tests/`, or `@example/core` otherwise.
