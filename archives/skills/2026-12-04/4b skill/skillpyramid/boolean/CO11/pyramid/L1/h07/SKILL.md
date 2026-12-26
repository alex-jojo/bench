---
name: CO-co11-h07
description: |
  Determines team ownership based on directory structure, prioritizing `payments` directory after `sdk/src/` or `sdk/tests/` using a reusable module.
---

# Team Determination for File Paths

## Purpose
Assigns team ownership based on directory structure, prioritizing `payments` directory after `sdk/src/` or `sdk/tests/` using a reusable module.

## When to Use
- File paths starting with `sdk/src/` or `sdk/tests/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are checked first for `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: checks for `payments` directory immediately after `sdk/src/` or `sdk/tests/`]
2. If condition a is met, assign team `@example/payments`.
3. If not, check for `v2` directory component (condition d) → assign `@example/core`.
4. If not, check for `models` directory component (condition e) → assign `@example/sdk-tooling`.
5. Default to `@example/quality`.

## Verification
- Confirm `payments` directory is immediately after `sdk/src/` or `sdk/tests/` using the reusable module.
- Ensure no other conditions (e.g., `v2`, `models`) override the priority of condition a.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- The reusable module ensures condition a is checked first, overriding deeper directories like `v2` or `models`.

## Output
`@example/payments` if `payments` is the immediate directory after `sdk/src/` or `sdk/tests/`; otherwise, follows conditions d, e, or default.
