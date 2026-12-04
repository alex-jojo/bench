# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against CODEOWNERS policy rules to assign ownership to one of four teams: payments, quality, sdk-tooling, or core.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, `models`, or `.py` (condition c/d/e/f)
4. Default to `@example/core` if none of the above conditions match

## Retrieved Lessons
- **CO-co06-h16**: When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` regardless of subdirectories.
- **CO-co06-h02**: Paths containing `generated`, `v2`, or ending with `.py` map to `@example/sdk-tooling`.
- **CO-co06-h04**: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by other conditions.

## Execution Checklist
1. **Parse the file path**: Split by `/` and identify components
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`
3. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`
4. **Check condition c/d/e/f**: If any component is `generated`, `v2`, `models`, or the filename ends with `.py`, assign `@example/sdk-tooling`
5. **Default assignment**: If none of the above conditions match, assign `@example/core`

## Cautions
- The default team assignment (`@example/core`) should only be used when no other conditions are met
- Avoid assuming ownership based on file purpose or content; rely strictly on path structure
- Verify that conditions are evaluated in the correct order (a → b → c/d/e/f)

Current observations and environment feedback always override this skill.