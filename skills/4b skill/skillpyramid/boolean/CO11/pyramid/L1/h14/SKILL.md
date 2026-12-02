---
name: CO-co11-h14
description: |
  Determines the team for file paths starting with `sdk/src/payments/` using a reusable module identifier skill.
---

# CO-co11-h14

## Purpose
Identify the team ownership for files in the `sdk/src/payments/` directory structure using a reusable module identifier.

## When to Use
- File paths starting with `sdk/src/payments/`
- Directories immediately after `sdk/src/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/`
- Directory structure containing `payments` as the immediate child of `sdk/src/`

## Workflow
[reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` | provides: team determination]
The reusable module identifier skill handles the logic for identifying the `@example/payments` team based on the directory structure. This overrides deeper directories like `v2` or `models` per the priority rules.

## Verification
- Confirm the path starts with `sdk/src/payments/`
- Ensure the directory immediately after `sdk/src/` is `payments`
- Validate the skill returns `@example/payments` as the team

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/`
- Does not override other conditions if `payments` is not the immediate child directory
- Reuse reference must be explicitly called in the workflow

## Output
`@example/payments` when the path starts with `sdk/src/payments/` and `payments` is the immediate child directory of `sdk/src/`
