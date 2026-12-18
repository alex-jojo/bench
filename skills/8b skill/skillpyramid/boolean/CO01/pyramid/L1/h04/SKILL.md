---
name: co-co01-h04
description: |
  Determines team ownership for paths containing `generated`, `v2`, or `models` directories, prioritizing these over payments-specific rules
---

# Path Ownership Determination

## Purpose
Maps file paths to team ownership based on directory structures, prioritizing `generated`, `v2`, or `models` directories over payments-specific rules.

## When to Use
- Paths containing `generated`, `v2`, or `models` directories at any depth
- Paths not matching payments-specific ownership rules

## Inputs / Expected Context
- File path string
- No payments-specific ownership rules should override this rule unless explicitly handled

## Workflow
1. [reuse skill: determine-payments-ownership | when: path matches payments prefix | provides: payments team ownership]
2. If payments ownership is determined, return result
3. Split the path by `/`
4. Check for directory components matching `generated`, `v2`, or `models` at any depth
5. If found, return `@example/sdk-tooling`
6. If no matching directories, default to `@example/core`

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` use payments ownership
- Ensure paths like `sdk/src/orders/v2/generated/models/file.py` return `@example/sdk-tooling`
- Validate paths like `sdk/src/utils/file.py` default to `@example/core`

## Constraints / Guardrails
- Payments-specific rules must be explicitly handled before this workflow
- Only valid for paths not matching payments ownership criteria
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory

## Output
- `@example/sdk-tooling` for paths with `generated`, `v2`, or `models` directories
- `@example/core` for paths with no matching directories
