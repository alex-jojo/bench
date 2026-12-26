---
name: CO-co10-h14
description: |
  Provisional Skill for File Ownership Determination with Shared Rule
---

# Provisional Skill for File Ownership Determination

## Purpose
Determine file ownership based on specific combinations of directory structure and filename patterns, with fallback to shared rule for immediate `payments` directories.

## When to Use
Use when evaluating file paths in `sdk/tests/` directories that may involve `payments` subdirectories but require special handling for Python files.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: file path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team ownership determination for `@example/payments`]
2. If the shared rule assigns `@example/payments`, skip further checks.
3. If not, check if the file path satisfies **a** (immediate `payments` directory) **and** **f** (filename ends with `.py`).
4. If true, assign **`@example/sdk-tooling`**.
5. Otherwise, proceed with default evaluation steps (not shown).

## Verification
- Confirm that `check-immediate-payments-directory` correctly identifies `@example/payments` for `sdk/src/payments/` or `sdk/tests/payments/` paths.
- Validate that `@example/sdk-tooling` is assigned only when **a AND f** are met.
- Ensure no other conditions (like `v2`, `generated`, or `models`) are incorrectly considered.

## Constraints / Guardrails
- Only applies to files in `sdk/tests/payments/...` directories.
- Requires explicit `@example/sdk-tooling` assignment for Python files in `payments` directories.
- Depends on `check-immediate-payments-directory` for core `payments` directory detection.

## Output
Team label **`@example/sdk-tooling`** if **a AND f** are met, otherwise pass to next evaluation step.
