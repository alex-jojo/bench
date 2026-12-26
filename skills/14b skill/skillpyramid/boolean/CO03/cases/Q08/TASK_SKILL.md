# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components in strict order: 
1. Check for immediate `payments` directory after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check for `sdk/tests/` with `generated`, `v2`, or `models` directories and `.py` files (condition b + c/d/e + f)
3. If not, check for `generated`, `v2`, or `models` directories with `.py` files (conditions c/d/e + f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritizes directory structure evaluation, ensuring `@example/payments` takes precedence when applicable.
- **ordered-path-team-assignment**: Uses sequential condition checking, ensuring conditions are evaluated in strict order (a > b > c/d/e/f).
- **CO-co03-h14**: Confirms that `@example/payments` is assigned when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, regardless of deeper directories like `generated` or `models`.

## Execution Checklist
1. **Split the path** on `/` to identify components
2. **Check condition a**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` immediately
3. **If condition a is false**, check:
   - If the path starts with `sdk/tests/` (condition b)
   - AND any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
   - AND the filename ends with `.py` (condition f)
   - If true, assign `@example/sdk-tooling`
   - If false, assign `@example/quality`
4. **If condition b is false**, check:
   - If any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
   - AND the filename ends with `.py` (condition f)
   - If true, assign `@example/sdk-tooling`
5. **If all conditions are false**, assign `@example/core`

## Cautions
- Conditions are evaluated in strict order: **a > b > c/d/e/f**
- `@example/payments` takes precedence over all other conditions when applicable
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met
- File extension (e.g., `.ts`) does not affect team assignment unless explicitly tied to a condition (e.g., `.py` in condition f)

Current observations and environment feedback always override this skill.