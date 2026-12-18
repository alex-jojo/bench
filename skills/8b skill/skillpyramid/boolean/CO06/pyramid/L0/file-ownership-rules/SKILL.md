---
name: file-ownership-rules
description: |
  Determines team ownership based on path conditions in priority order: payments directory, tests directory, generated/v2/models directories, and filename suffix.
---

# File Ownership Rules

## Purpose
Assign team ownership based on path conditions in a prioritized order.

## When to Use
When determining the team for a file path based on directory and filename patterns.

## Inputs / Expected Context
A file path string.

## Workflow
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.
3. Else, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`.
4. Else, if the filename ends with `.py` (condition **f**), assign to `@example/core`.

## Verification
Confirm the path against the conditions in order and validate the assigned team.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The filename suffix `.py` only triggers the default if none of the previous conditions are met.

## Output
The team name assigned based on the path conditions.
