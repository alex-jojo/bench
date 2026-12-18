---
name: team-ownership
description: |
  Determine the team owning a file path based on directory and filename patterns.
---

# Team Ownership Determination

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## When to Use
- When evaluating file ownership in a codebase with specific directory naming conventions
- For automated code organization and maintenance tasks

## Inputs / Expected Context
- File path string
- Predefined team ownership rules based on directory and filename patterns

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If yes, assign to @example/payments
2. If not, check for directory component `v2` (condition d)
   - If found, assign to @example/payments
3. If not, check for directory component `models` (condition e)
   - If found, assign to @example/quality
4. If not, check for directory component `generated` (condition c)
   - If found, assign to @example/sdk-tooling
5. If not, check if the path starts with `sdk/tests/` (condition b)
   - If yes, assign to @example/quality
6. Default to @example/core if none of the above conditions match

## Verification
- Confirm the assigned team matches known examples:
  - `sdk/src/payments/...` → @example/payments
  - `sdk/tests/payments/...` → @example/payments
  - `.../v2/...` → @example/payments
  - `.../models/...` → @example/quality
  - `.../generated/...` → @example/sdk-tooling
  - `sdk/tests/...` → @example/quality
  - All other paths → @example/core

## Constraints / Guardrails
- Conditions are evaluated in strict order; earlier conditions override later ones
- Filename extensions (like .py) are not directly used for team assignment
- Special handling for `v2` directories that override default behavior

## Output
- Team name from [@example/payments, @example/quality, @example/sdk-tooling, @example/core]
