# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Split the file path into directory components
2. Check condition a: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`
3. Check condition b: If path starts with `sdk/tests/`, assign to `@example/quality`
4. Check condition c/d/e: If path contains `generated`, `v2`, or `models` directories at any depth, assign to `@example/sdk-tooling`
5. Default (condition f): If filename ends with `.py`, assign to `@example/core`

## Retrieved Lessons
- Condition a takes priority over other conditions when path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- The presence of `generated`, `v2`, or `models` directories at any depth maps to `@example/sdk-tooling`
- `.py` files default to `@example/core` if no other conditions apply

## Execution Checklist
- Split path into components: `sdk`, `src`, `payments`, `v2`, `generated`, `models`, `refund.py`
- Verify condition a: Path starts with `sdk/src/payments/` → true
- Apply condition a: Assign to `@example/payments`
- Skip remaining conditions due to priority rule

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → f)
- Ensure path splitting accurately identifies directory components
- No directory or file name assumptions beyond explicit patterns

Current observations and environment feedback always override this skill.