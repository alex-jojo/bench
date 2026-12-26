# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path using prioritized conditions (payments module > test paths > generated/v2/models > default).

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. Check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. Check for directories named `generated`, `v2`, or `models` at any depth (conditions c/d/e) → @example/sdk-tooling
4. Default to @example/core if no conditions match

## Retrieved Lessons
- **sdk-path-to-payments-team**: Unconditionally maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to @example/payments
- **CO-co07-h02**: Assigns `@example/quality` for paths starting with `sdk/tests/` (excluding payments subdirectory)
- **CO-co07-h18**: Suggests `@example/core` as default for non-payments paths with no matching conditions
- **CO-co07-h05**: Confirmed `@example/payments` for paths with `generated` directory component

## Execution Checklist
1. Split path on `/` and identify directory components
2. Check condition a: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If true → Assign @example/payments
3. If not, check condition b: Does the path start with `sdk/tests/`?
   - If true → Assign @example/quality
4. If not, check conditions c/d/e: Does any directory component equal `generated`, `v2`, or `models`?
   - If true → Assign @example/sdk-tooling
5. If none of the above apply → Assign @example/core by default

## Cautions
- Do not assume team ownership based on filename extensions (e.g., `.ts`)
- Avoid conflating path depth with module ownership
- Ensure condition evaluation follows strict priority order (a > b > c/d/e > default)
- The presence of `orders/v1/custom/codecs` in the path does not trigger any specific condition

Current observations and environment feedback always override this skill.