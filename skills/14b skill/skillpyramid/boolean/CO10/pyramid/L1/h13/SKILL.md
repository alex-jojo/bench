---
name: CO-co10-h13
description: |
  Skill for Path-to-Team Assignment with immediate payments directory check
---

# Skill for Path-to-Team Assignment

## Purpose
Determine team ownership for SDK paths by first checking for immediate `payments` directory, then falling back to generated/models/.py patterns.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership, after checking for immediate `payments` directory.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: `@example/payments` if immediate `payments` directory is found]
2. If the above returns `@example/payments`, assign that team immediately
3. If not, check if the path contains `generated`, `models`, or ends with `.py` (satisfies **c**, **e**, or **f**)
4. If true, assign `@example/sdk-tooling`
5. If none of the above conditions are met, proceed with default evaluation

## Verification
- Confirm `check-immediate-payments-directory` correctly identifies `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Validate fallback to `@example/sdk-tooling` only when immediate `payments` directory is not found
- Ensure no other conditions override the immediate `payments` directory check

## Constraints / Guardrails
- Always prioritize `check-immediate-payments-directory` result
- Only fall back to generated/models/.py patterns when immediate `payments` directory is not found
- Does not consider nested directories or file extensions beyond the fallback check

## Output
Team label `@example/payments` if immediate `payments` directory is found, otherwise `@example/sdk-tooling` if generated/models/.py patterns are present
