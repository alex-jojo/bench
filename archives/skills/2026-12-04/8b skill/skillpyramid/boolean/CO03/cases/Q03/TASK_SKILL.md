# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into components
2. Check conditions in order: 
   - a: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`
   - b: If path starts with `sdk/tests/`, assign to `@example/quality`
   - c/d/e: If path contains `generated`, `v2`, or `models` directories at any depth, assign to `@example/sdk-tooling`
3. Use default (f) if all conditions fail: If filename ends with `.py`, assign to `@example/core`

## Retrieved Lessons
- Use ordered conditions with a default fallback as defined in sdk-team-ownership-rules
- Prioritize condition a over b, and b over c/d/e
- Avoid assumptions beyond explicit patterns in the path

## Execution Checklist
- Verify path starts with `sdk/tests/` (condition b)
- Confirm no higher-priority conditions (a) are met
- Check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
- Ensure filename does not end with `.py` (condition f)

## Cautions
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- No directory or file name assumptions beyond explicit patterns
- Overrides only occur when higher-priority conditions are met
- This assumes standard directory structure; may fail for non-conformant paths

Current observations and environment feedback always override this skill.