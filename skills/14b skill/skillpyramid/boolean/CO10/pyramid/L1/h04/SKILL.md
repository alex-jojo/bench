---
name: CO-co10-h04
description: |
  Skill: File Ownership Based on Path Components with Payments Check
---

### Skill: File Ownership Based on Path Components with Payments Check

## Purpose
Determine team ownership by first checking for the immediate `payments` directory in SDK paths, then applying fallback rules for other conditions.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership, prioritizing the `payments` directory check.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team label `@example/payments`]
2. If the above check returns `@example/payments`, assign that label immediately.
3. If not, split the file path on `/` to identify directory components.
4. Check if any directory component matches `generated` (c), `v2` (d), or `models` (e).
5. Check if the filename ends with `.py` (f).
6. If condition 3 (`(c OR d OR e) AND f`) is true, assign `@example/core`.
7. If none of the above, default to `@example/sdk-tooling`.

## Verification
- Confirm the reuse reference correctly identifies `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Validate that deeper components like `v2` or `models` do not override the `payments` check.
- Ensure condition 3 (`(c OR d OR e) AND f`) correctly maps to `@example/core` when applicable.
- Verify fallback to `@example/sdk-tooling` only when no other conditions are met.

## Constraints / Guardrails
- The `check-immediate-payments-directory` reuse reference takes precedence over all other conditions.
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`.
- Does not consider nested directories or file extensions unless explicitly checked in fallback conditions.

## Output
Team label `@example/payments` if immediate payments directory is found, otherwise `@example/core` if condition 3 is met, or `@example/sdk-tooling` as default.
