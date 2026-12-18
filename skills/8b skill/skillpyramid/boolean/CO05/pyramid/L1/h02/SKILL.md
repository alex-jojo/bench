---
name: co-co05-h02
description: |
  Delegates ownership determination to the broader skill for paths not covered by specific conditions.
---

# CO-co05-h02: Default Ownership Determination

## Purpose
Delegates ownership determination to the broader `determine-payments-ownership` skill for paths that do not meet any of the specific conditions (a-f) defined in that skill.

## When to Use
When evaluating file ownership for paths that do not match any of the specific conditions (a-f) in the `determine-payments-ownership` skill.

## Inputs / Expected Context
- A file path string
- A list of team ownership rules (implicitly handled by the broader skill)

## Workflow
[reuse skill: determine-payments-ownership | when: no conditions met | provides: default team assignment]

## Verification
- Confirm paths not covered by specific conditions are delegated to `determine-payments-ownership` for default handling.

## Constraints / Guardrails
- Only applies when none of the conditions (a-f) in `determine-payments-ownership` are met.
- Preserves the broader skill's logic for all condition checks and default behavior.

## Output
- Team ownership label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`)
