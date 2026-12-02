# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory in `sdk/src/` or `sdk/tests/`) 
2. Check if the path starts with `sdk/tests/` (condition **b**)
3. Check for `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**) at any depth
4. Default to `@example/core` if none of the above conditions apply

## Retrieved Lessons
- CO-co10-h08: Payments directory paths (`sdk/src/payments/` or `sdk/tests/payments/`) map to `@example/payments`
- CO-co10-h04: Paths with `generated`, `v2`, or `models` directories but no higher-priority conditions default to `@example/core`
- CO-co10-h07: Delegates to shared logic for exact payments directory patterns
- CO-co10-h18: Uses shared logic for `generated/v2/models` directory patterns
- CO-co10-h14: Test paths (`sdk/tests/`) map to `@example/quality` unless overridden

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, return `@example/payments`
- Check if path starts with `sdk/tests/` → if yes, return `@example/quality`
- Check if path contains `generated`, `v2`, or `models` directories at any depth → if yes, return `@example/core` (unless overridden by higher-priority conditions)
- If none of the above, return `@example/core` as default

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Filename extensions only apply if all conditions fail
- Avoid assuming nested `payments` directories or ambiguous path structures
- Correctly handle paths like `sdk/src/orders/v2/custom/models/dispatch.ts` with `v2` and `models` directories

Current observations and environment feedback always override this skill.