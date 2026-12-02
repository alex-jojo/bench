# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path structure against prioritized conditions to assign the correct team.

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
4. Use the default pattern for filenames ending with `.py` (condition f)

## Retrieved Lessons
- Prioritize condition a over condition b: Paths under `sdk/tests/payments/` belong to `@example/payments` even if they start with `sdk/tests/`
- Treat `generated` directories as separate from `payments` directories
- The filename suffix only affects condition b (`.py` files under `sdk/tests/`)

## Execution Checklist
- Check if the path contains `sdk/src/payments/` or `sdk/tests/payments/` → if yes, assign to `@example/payments`
- If not, check if the path starts with `sdk/tests/` → if yes, assign to `@example/quality`
- If not, check for any `generated`, `v2`, or `models` directories at any depth → if found, assign to `@example/sdk-tooling`
- If none of the above, check if the filename ends with `.py` → if yes, assign to `@example/core`

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e
- Avoid assuming directory nesting patterns not explicitly documented
- The filename suffix only affects condition b (`.py` files under `sdk/tests/`)

Current observations and environment feedback always override this skill.