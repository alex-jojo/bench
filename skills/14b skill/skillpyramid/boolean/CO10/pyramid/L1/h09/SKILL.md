---
name: CO-co10-h09
description: |
  Determine team ownership for test paths with v2 directory
---

# Check Test Path with v2 Directory

## Purpose
Assign ownership to **@example/core** for test paths containing `v2` directory, after checking for immediate payments directory precedence.

## When to Use
Use when evaluating file paths starting with `sdk/tests/` that may contain `v2`, `generated`, or `models` directories.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/ or sdk/tests/ | provides: immediate payments directory check]
2. If the path starts with `sdk/tests/` and contains `v2` (any depth), assign **@example/core**
3. If the path starts with `sdk/tests/` and contains `generated` or `models` (any depth), assign **@example/core**
4. Otherwise, default to **@example/sdk-tooling** for test files without special markers

## Verification
- Confirm path starts with `sdk/tests/` and contains `v2`, `generated`, or `models`
- Validate that immediate payments directory check is performed first
- Ensure fallback to **@example/sdk-tooling** when no special markers are present

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`
- Requires explicit check for immediate payments directory first
- Takes precedence over filename patterns or nested directories

## Output
Team label **@example/core** if conditions met, **@example/payments** for immediate payments paths, or **@example/sdk-tooling** as fallback
