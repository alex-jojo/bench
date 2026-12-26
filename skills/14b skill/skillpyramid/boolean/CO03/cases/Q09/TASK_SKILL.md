# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components in strict order: 
1. Check for immediate `payments` directory after `sdk/src/` or `sdk/tests/` (condition a)
2. Check for `sdk/tests/` paths with `generated`, `v2`, or `models` directories and `.py` files (condition b + c/d/e/f)
3. Check for `generated`, `v2`, or `models` directories with `.py` files (conditions c/d/e + f)
4. Default to `@example/core`

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritizes specific module indicators in path
- **ordered-path-team-assignment**: Uses prioritized condition evaluation
- **CO-co03-h11**: Recognizes refund.py as payment-related
- **CO-co03-h14**: Confirms `payments` directory takes precedence over nested `generated`/`models` directories

## Execution Checklist
1. **Check for condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If true: Assign `@example/payments` immediately
2. **Else check for condition b**: Does the path start with `sdk/tests/`?
   - If true: Check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py`
     - If true: Assign `@example/sdk-tooling`
     - Else: Assign `@example/quality`
3. **Else check for conditions c/d/e + f**: Are there any `generated`, `v2`, or `models` directories AND does filename end with `.py`?
   - If true: Assign `@example/sdk-tooling`
4. **Else**: Assign `@example/core`

## Cautions
- Conditions must be evaluated in strict order: **a > b > c/d/e/f**
- `@example/payments` takes precedence over all other conditions when applicable
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met

Current observations and environment feedback always override this skill.