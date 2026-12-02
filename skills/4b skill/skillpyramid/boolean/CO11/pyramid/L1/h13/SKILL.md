---
name: CO-co11-h13
description: |
  Determines the team for files in the sdk/tests/ directory, using a reusable module for payments directory validation.
---

# CO-co11-h13: Tests Team Identifier

## Purpose
Identifies the team ownership for files in the `sdk/tests/` directory structure, incorporating a reusable payment module validation.

## When to Use
- File paths starting with `sdk/tests/`
- Paths that may include `v2`, `models`, or other directories
- When the `payments-module-identifier` skill is applicable

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team ownership for payments directory]
2. If the above is not met, check if the path starts with `sdk/tests/`. If true, assign team `@example/core`.
3. If the path includes `v2`, `generated`, or `models` directories, assign team `@example/core` (as confirmed by feedback).
4. If none of the above conditions are met, default to `@example/core`.

## Verification
- Confirm the path starts with `sdk/tests/` or contains `payments` as an immediate child directory.
- Ensure the `payments-module-identifier` is used when applicable.
- Validate that `@example/core` is the correct team when no other conditions are met.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`.
- The `payments-module-identifier` takes precedence when the path meets its conditions.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/core` when the path starts with `sdk/tests/` or includes `v2`, `generated`, or `models` directories, unless the `payments-module-identifier` applies.
