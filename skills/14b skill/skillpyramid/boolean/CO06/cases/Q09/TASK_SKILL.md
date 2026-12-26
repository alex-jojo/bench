# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) based on CODEOWNERS rules.

## Possible Strategies
Evaluate path conditions in strict hierarchical order:
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **CO-co06-h01**: Paths starting with `sdk/src/payments/` always map to `@example/payments`, even with deeper `v2` or `generated` directories.
- **hierarchical-path-evaluation**: Condition a takes precedence over all other conditions. Only evaluate deeper conditions if a is false.
- **CO-co06-h13**: The presence of `models` or `v1` in deeper directories does not override condition a when it is true.

## Execution Checklist
1. Split the file path on `/` and identify the directory structure
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - If true, assign `@example/payments` immediately
3. If not, check if the path starts with `sdk/tests/`
   - If true, assign `@example/core` (per hierarchical-path-evaluation)
4. If neither a nor b apply, check for presence of:
   - `generated` (c)
   - `v2` (d)
   - `models` (e)
   - If any of these are present, assign `@example/sdk-tooling` (per CO-co06-h02)
5. If none of the above apply, assign `@example/core`

## Cautions
- Strictly follow evaluation order: a > b > c/d/e > default
- Condition a takes precedence even if deeper directories contain `models` or `v2`
- Do not assume `.py` files (condition f) influence team assignment unless no higher conditions apply
- The presence of `v1` or `custom` in the path has no impact on team assignment

Current observations and environment feedback always override this skill.