---
name: sdk-payments-tests
description: |
  Determines team ownership based on prioritized directory structure rules, prioritizing test directories over payments directories, which in turn override generated/v2/models directories, with @example/core as default.
---

# Team Ownership Determination

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## When to Use
For files in the SDK repository to determine ownership team.

## Inputs / Expected Context
A file path within the SDK repository.

## Workflow
1. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality`.
2. Else if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a), assign to `@example/payments`.
3. Else if any directory component is `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`.
4. Default to `@example/core` if none of the above apply.

## Verification
Confirm the team assignment matches the prioritized rules for the given path.

## Constraints / Guardrails
- Conditions are evaluated in strict order; earlier conditions override later ones.
- Filename extensions (e.g., `.py`, `.ts`) are irrelevant to team assignment.
- Nested directories are evaluated for conditions at any depth.

## Output
The team label (`@example/quality`, `@example/payments`, `@example/sdk-tooling`, or `@example/core`) for the file path.
