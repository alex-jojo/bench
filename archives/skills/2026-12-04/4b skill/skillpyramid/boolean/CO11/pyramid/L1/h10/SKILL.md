---
name: CO-co11-h10
description: |
  Determines the team based on the file path's directory structure, using a reuse reference to the payments-module-identifier skill for unambiguous team assignment.
---

# CO-co11-h10

## Purpose
Identify the team ownership for files in the `sdk/tests/` directory structure by leveraging the payments-module-identifier skill for unambiguous team assignment.

## When to Use
- Paths starting with `sdk/tests/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are exactly `payments` (via reuse reference)

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. Check if the path starts with `sdk/tests/`.
2. [reuse skill: payments-module-identifier | when: path starts with sdk/tests/ | provides: team ownership via payments directory check]
3. The `payments-module-identifier` skill will automatically handle directory structure validation and team assignment based on the `payments` directory condition.
4. Deeper directories like `v2`, `generated`, or `models` are ignored in this context.

## Verification
- Confirm the path starts with `sdk/tests/`.
- Ensure the `payments-module-identifier` skill correctly identifies the team based on the directory structure.
- Validate that no other conditions (e.g., `generated`, `v2`, `models`) override this rule.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`.
- The `payments-module-identifier` skill must be correctly configured to prioritize condition a over other conditions.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/quality` when the path starts with `sdk/tests/`, with team override via `payments-module-identifier` if the directory structure meets condition a.
