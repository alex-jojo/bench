---
name: file-ownership-default
description: |
  Determines team ownership for files not matching specific directory rules, defaulting to @example/core for Python files
---

# File Ownership Default Rule

## Purpose
Assigns team ownership to files that don't meet specific directory-based rules, defaulting to `@example/core` for Python files.

## When to Use
- Files not matching payments, tests, or special directory patterns
- Files ending with `.py` when no other rules apply

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path analysis | provides: payments check]
   - If the result is `@example/payments`, return that
   - Else, proceed to evaluate other conditions

2. Check if the path starts with `sdk/tests/` (condition b)
   - If true, return `@example/quality`

3. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
   - If true, return `@example/sdk-tooling`

4. If the filename ends with `.py` and no previous conditions matched
   - Return `@example/core`

## Verification
- Confirm paths like `sdk/src/other/dir/file.py` return `@example/core`
- Ensure paths like `sdk/tests/unit/test.py` return `@example/quality`
- Validate paths with special directories like `sdk/src/other/generated/file.py` return `@example/sdk-tooling`

## Constraints / Guardrails
- Must evaluate payments check first (condition a)
- Does not override team ownership for files matching other conditions
- Only applies to files ending with `.py` when no other rules match

## Output
- `@example/payments` if condition a matches
- `@example/quality` if condition b matches
- `@example/sdk-tooling` if conditions c/d/e match
- `@example/core` for unclassified .py files
