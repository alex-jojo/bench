---
name: hierarchical-path-evaluation
description: |
  Determine team ownership by evaluating path conditions in a strict hierarchical order.
---

# Hierarchical Path Evaluation for Team Assignment

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership, ensuring consistent and predictable outcomes across the codebase.

## When to Use
When determining which team owns a file based on its path, especially in repositories with a complex directory structure and overlapping conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v2/generated/codecs/refund_codec.py`)
- Predefined conditions:
  - **a**: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
  - **b**: Path starts with `sdk/tests/`
  - **c/d/e**: Contains `generated`, `v2`, or `models` directories at any depth
  - **f**: Filename ends with `.py`

## Workflow
1. **Check Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` immediately (handled by CO-co06-h01, CO-co06-h06, CO-co06-h09, CO-co06-h10, CO-co06-h13, CO-co06-h16, CO-co06-h17).
2. **Check Condition b**: If the path starts with `sdk/tests/` but does not satisfy **a**, assign to `@example/core` (CO-co06-h07, CO-co06-h08).
3. **Check Conditions c/d/e**: If none of **a** or **b** apply, check for the presence of `generated`, `v2`, or `models` directories at any depth:
   - If all three (`generated`, `v2`, and `models`) are present, assign to `@example/core` (CO-co06-h15, CO-co06-h18).
   - If only `generated`/`v2`/`models` are present, assign to `@example/sdk-tooling` (CO-co06-h02, CO-co06-h03, CO-co06-h04).
4. **Check Condition f**: If none of the above apply and the filename ends with `.py`, assign to `@example/sdk-tooling` (CO-co06-h05, CO-co06-h20).
5. **Default**: If no conditions match, assign to `@example/core` (CO-co06-h11, CO-co06-h19).

## Verification
- Confirm that the evaluation order strictly follows **a > b > c/d/e > f**.
- Ensure that the first matching condition determines the team, with no overrides from later conditions.
- Validate that edge cases (e.g., paths with multiple matching conditions) are resolved correctly based on priority.

## Constraints / Guardrails
- Do not assume that `sdk/tests/` paths automatically map to `@example/quality` without checking earlier conditions.
- Avoid conflating directory depth with condition priority (e.g., `models` in a deeper directory still satisfies condition **e**).
- Ensure that `.py` files (condition **f**) are only considered if no higher-priority conditions apply.

## Output
A team label (`@example/payments`, `@example/core`, `@example/sdk-tooling`, or `@example/quality`) determined by the first-matching condition in the specified hierarchy.
