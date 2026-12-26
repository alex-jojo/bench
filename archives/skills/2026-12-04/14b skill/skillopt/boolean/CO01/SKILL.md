

## Condition Evaluation Order
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → label: @example/payments
2. Check if the path starts with `sdk/tests/` (condition b) → label: @example/quality
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, e) → label: @example/sdk-tooling
4. Default: @example/core

## Special Handling for Test Paths
Paths starting with `sdk/tests/` (condition b) must be evaluated before checking for generated/v2/models directories to ensure correct team assignment.

## Critical Path Component Priority
When evaluating condition a, only consider the directory immediately following `sdk/src/` or `sdk/tests/`. Ignore subsequent directory names, filenames, and business context.

## Directory Depth Clarification
For conditions c (generated), d (v2), and e (models), a matching directory component can appear at any depth in the path, not just immediately adjacent to the filename. For example: `sdk/src/orders/v2/generated/models/file.py` satisfies all three conditions.
