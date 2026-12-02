---
name: CO-co02-h10
description: |
  Determines the team for file paths under `sdk/tests/` by delegating to shared payments-core-logic skill.
---

# CO-co02-h10: Tests Directory Team Determination

## Purpose
Identifies the correct team for files in `sdk/tests/` directories by delegating to the shared `payments-core-logic` skill.

## When to Use
- When the file path starts with `sdk/tests/`
- When the path requires evaluating directory structure (e.g., `generated`, `v2`, `models`)

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the file path starts with `sdk/tests/`.
2. If true, delegate to `payments-core-logic` for team determination.
3. `payments-core-logic` evaluates conditions a, c, d, e, and default to determine the team.

## Verification
- Confirm that the skill correctly delegates to `payments-core-logic` for `sdk/tests/` paths.
- Validate that `payments-core-logic` handles versioning, generated/models, and other directory-based rules.

## Constraints / Guardrails
- Only delegate to `payments-core-logic` when the path starts with `sdk/tests/`.
- Preserve the original logic for paths not under `sdk/tests/`.

## Output
[reuse skill: payments-core-logic | when: path starts with `sdk/tests/` | provides: team determination logic]
