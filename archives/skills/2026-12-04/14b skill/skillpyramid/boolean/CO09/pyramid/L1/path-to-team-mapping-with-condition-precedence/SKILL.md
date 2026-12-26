---
name: path-to-team-mapping-with-condition-precedence
description: |
  Ordered evaluation of path conditions (a: payments module, b: tests path, c/d/e: generated/v2/models, f: .py files) to assign team ownership with explicit precedence rules and fallback defaults
---

# Path-to-Team Mapping with Condition Precedence

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## When to Use
When evaluating file paths in a repository structure with specific team ownership rules for SDK modules, test files, and generated code

## Inputs / Expected Context
- File path string
- Directory structure with potential components: payments, tests, generated, v2, models
- File extension (particularly .py files)

## Workflow
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
   - If true → assign `@example/payments`
2. Else if path starts with `sdk/tests/` (condition b)
   - If true → assign `@example/quality`
3. Else if any directory component is `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
   - If true → assign `@example/sdk-tooling`
4. Else default to `@example/core`

## Verification
- Confirm that condition a takes precedence over all other conditions
- Validate that paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a
- Ensure that generated/v2/models directories with .py files map to `@example/sdk-tooling` when no higher conditions apply
- Verify default assignment to `@example/core` for all other cases

## Constraints / Guardrails
- Condition a (payments module) always takes precedence
- Condition b (tests path) only applies when condition a is false
- Generated/v2/models directories only trigger `@example/sdk-tooling` when combined with .py files
- Default assignment to `@example/core` is only used when no other conditions apply

## Output
Team ownership label from [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on hierarchical condition evaluation
