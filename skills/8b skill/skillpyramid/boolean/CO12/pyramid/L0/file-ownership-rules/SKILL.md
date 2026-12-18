---
name: file-ownership-rules
description: |
  Determines team ownership based on file path patterns with priority for payments directories, tests paths, and generated/v2/models + .py files.
---

# File Ownership Rules

## Purpose
Assigns file paths to teams based on directory and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files for @example/core.

## When to Use
When evaluating file ownership in the sdk/src or sdk/tests directories with .py or .ts files.

## Inputs / Expected Context
- File path string
- Team ownership labels: @example/core, @example/payments, @example/quality, @example/sdk-tooling

## Workflow
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check if path contains `generated`, `v2`, or `models` directories **and** filename ends with .py (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling

## Verification
Confirm team assignment matches expected patterns:
- Payments directory (sdk/src/payments/ or sdk/tests/payments/) → payments
- Tests directory (sdk/tests/...) → quality
- Generated/v2/models + .py → core
- All other cases → sdk-tooling

## Constraints / Guardrails
- Prioritize payments directories (a) > tests paths (b) > generated/v2/models + .py (c/d/e + f) > default
- Maintain original order for non-conflicting cases
- Do not assume file content or business logic

## Output
Team ownership label: @example/core, @example/payments, @example/quality, or @example/sdk-tooling
