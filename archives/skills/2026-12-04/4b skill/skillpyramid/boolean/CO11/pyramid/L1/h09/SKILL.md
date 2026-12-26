---
name: CO-co11-h09
description: |
  Determines the team ownership for file paths based on directory structure and priority rules.
---

# CO-co11-h09: Team Determination by Directory Structure

## Purpose
Identifies the team ownership for file paths using priority-based directory checks.

## When to Use
- File paths with potential team assignments based on directory structure
- Priority rules: payments directory > generated/v2/models > sdk/tests/

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `generated`, `v2`, `models`, or `tests`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team ownership based on payments directory]
   - If this skill returns `@example/payments`, team is `@example/payments`.
2. Check for `generated`, `v2`, or `models` directories at any depth in the path.
   - If any of these directories are present, team is `@example/sdk-tooling`.
3. If none of the above, check if the path starts with `sdk/tests/`.
   - If true, team is `@example/sdk-tooling`.

## Verification
- Confirm the directory structure matches the priority rules.
- Validate that `payments` directories override other conditions as specified.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/` or `sdk/tests/`.
- `payments` directories immediately after `sdk/src/` or `sdk/tests/` take precedence over other conditions.
- `generated`, `v2`, and `models` directories at any depth override `sdk/tests/` if present.

## Output
- `@example/payments` if `payments` directory is present immediately after `sdk/src/` or `sdk/tests/`.
- `@example/sdk-tooling` if `generated`, `v2`, or `models` directories are present at any depth, or if the path starts with `sdk/tests/` and no higher-priority conditions are met.
