# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on predefined conditions and rules.

## Possible Strategies
Evaluate path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, `models` directories or `.py` extension (conditions c/d/e/f)

## Retrieved Lessons
- **CO-co06-h04**: File paths starting with `sdk/tests/` map to `@example/quality`, not `@example/core`
- **CO-co06-h02**: Paths with `generated`, `v2`, `models`, or `.py` map to `@example/sdk-tooling`
- **CO-co06-h16**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments`

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign `@example/quality`
3. **Check condition c/d/e/f**: Does the path contain `generated`, `v2`, `models` at any depth, or end with `.py`?
   - If yes, assign `@example/sdk-tooling`
4. **Default**: If none of the above, assign `@example/core`

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c/d/e/f)
- Avoid assuming `@example/core` for test files unless explicitly required
- `v2` and `generated` may map to different teams depending on context, but current evidence maps them to `@example/sdk-tooling`

Current observations and environment feedback always override this skill.