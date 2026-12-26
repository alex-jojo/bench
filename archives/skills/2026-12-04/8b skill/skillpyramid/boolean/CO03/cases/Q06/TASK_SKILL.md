# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into components using `/` as the delimiter
2. Check conditions in priority order:
   - Condition a: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Condition b: Check if path starts with `sdk/tests/`
   - Condition c/d/e: Check for presence of `generated`, `v2`, or `models` directories at any depth
   - Default (condition f): Check if filename ends with `.py`
3. Map the first matching condition to the appropriate team label

## Retrieved Lessons
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- The presence of `generated` directories at any depth triggers the `@example/sdk-tooling` team
- File extensions are only considered if higher-priority conditions are not met

## Execution Checklist
- Verify path starts with `sdk/src/` or `sdk/tests/` for condition a/b
- Scan all directory components for `generated`, `v2`, or `models` for conditions c/d/e
- Check filename extension for condition f if no higher-priority conditions match
- Select the first valid condition's corresponding team label

## Cautions
- Assumes CODEOWNERS policy follows specified path rules
- Nested directory structures may require deeper scanning for conditions c/d/e
- Overrides only occur when higher-priority conditions are met

Current observations and environment feedback always override this skill.