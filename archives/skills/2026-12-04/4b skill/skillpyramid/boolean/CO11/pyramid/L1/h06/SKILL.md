---
name: CO-co11-h06
description: |
  Determines team ownership based on file path structure, prioritizing the presence of the `payments` directory after `sdk/src/` or `sdk/tests/` using a reusable module.
---

# CO-co11-h06: Team Identification by Path Structure

## Purpose
Identify the correct team for a file based on its path, with priority given to the `payments` directory immediately after `sdk/src/` or `sdk/tests/`.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Paths with `generated`, `v2`, or `models` directories in deeper layers
- Files with `.py` extensions in `models` directories

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team ownership]
2. If the path starts with `sdk/tests/` or contains both `generated` and `v2` directories, assign team `@example/quality`.
3. If the filename ends with `.py` and the path contains the `models` directory, assign team `@example/sdk-tooling`.
4. Otherwise, assign the default team `@example/core`.

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/` for the first condition.
- Ensure the reuse reference correctly delegates to `payments-module-identifier` for paths meeting its criteria.
- Validate that deeper directories like `generated`, `v2`, or `models` do not override the first condition.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- The reuse reference must be explicitly called for the first condition.
- The `payments-module-identifier` takes precedence over deeper directory checks.

## Output
- `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- `@example/quality` if the path starts with `sdk/tests/` or contains `generated` and `v2`
- `@example/sdk-tooling` if the filename ends with `.py` and the path contains `models`
- `@example/core` otherwise
