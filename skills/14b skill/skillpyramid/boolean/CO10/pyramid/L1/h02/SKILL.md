---
name: CO-co10-h02
description: |
  Skill: Path-based Team Assignment for SDK Test Files (with payments check)
---

# Path-based Team Assignment for SDK Test Files

## Purpose
Assign team ownership for files in `sdk/tests/` directory based on directory structure and file type, with priority to immediate payments directory check.

## When to Use
Use when evaluating file paths in the `sdk/tests/` directory to determine team ownership, especially for test files in v2 subdirectories.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment to @example/payments]
2. If payments check fails, evaluate secondary conditions:
   a. Check if path starts with `sdk/tests/` (fact **b**) AND contains `v2` directory (fact **d**) → assign @example/quality
   b. Check if path contains `generated` (fact **c**) OR `models` (fact **e**) → assign @example/sdk-tooling
3. If none apply, default to @example/core

## Verification
- Confirm payments check is executed first and overrides all other conditions when applicable
- Validate that `sdk/tests/v2/` paths without payments directory correctly trigger @example/quality
- Ensure generated/models directories in non-payments paths trigger @example/sdk-tooling
- Verify default @example/core is used for all other cases

## Constraints / Guardrails
- Payments check takes precedence over all other conditions
- Only applies to paths starting with `sdk/tests/` for quality assignment
- Generated/models directories must be explicitly present in path (not just filename)
- File extensions (like .test.ts) are not considered in this skill

## Output
Team label based on:
1. @example/payments (if immediate payments directory found)
2. @example/quality (if sdk/tests/v2 path)
3. @example/sdk-tooling (if generated/models directories present)
4. @example/core (default)
