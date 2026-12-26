# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership labels based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. Check if path starts with `sdk/tests/` (condition b)
4. Check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
5. Use default rule for `.py` files if all conditions fail (condition f)

## Retrieved Lessons
- Conditions must be evaluated in strict order (a → b → c/d/e → f)
- The presence of `generated`, `v2`, or `models` directories at any depth triggers the `@example/sdk-tooling` team
- `.py` files are only considered if no higher-priority conditions apply

## Execution Checklist
- Verify path starts with `sdk/src/` or `sdk/tests/`
- Check for immediate `payments` directory (condition a)
- Confirm path starts with `sdk/tests/` (condition b)
- Scan all directories for `generated`, `v2`, or `models` (condition c/d/e)
- If no conditions match, check if filename ends with `.py` (condition f)

## Cautions
- Conditions override each other based on evaluation order
- Do not assume directory contents beyond explicit patterns
- The `@example/sdk-tooling` team takes precedence over `.py` files when multiple conditions apply

Current observations and environment feedback always override this skill.