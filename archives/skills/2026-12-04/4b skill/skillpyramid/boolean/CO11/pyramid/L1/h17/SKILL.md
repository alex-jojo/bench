---
name: CO-co11-h17
description: |
  Determines the team based on directory structure, prioritizing `payments` directory after `sdk/src/` or `sdk/tests/` and checking for `v2` if not applicable.
---

# CO-co11-h17: Directory-Based Team Assignment

## Purpose
Assigns the correct team based on directory structure, prioritizing `payments` directory after `sdk/src/` or `sdk/tests/` and checking for `v2` if not applicable.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Paths containing a `v2` directory component
- Paths with other directory patterns requiring further analysis

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models` components

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team ownership]
2. If the path does not start with `sdk/src/payments/` or `sdk/tests/payments/`, check for a `v2` directory component.
3. If a `v2` directory component is present, assign team `@example/core`.
4. If no `v2` directory component is found, further analysis is required based on other directory patterns.

## Verification
- Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and use the `payments-module-identifier` skill.
- Check for `v2` directory components to determine team assignment.
- Ensure no other conditions override the `payments` directory check.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- `v2` check is only performed if `payments` directory is not present.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
- `@example/payments` if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- `@example/core` if `v2` directory component is present
- Further analysis required for other directory patterns
