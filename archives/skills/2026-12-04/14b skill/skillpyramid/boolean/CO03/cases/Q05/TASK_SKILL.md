# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on the repository's CODEOWNERS policy using structured condition evaluation.

## Possible Strategies
Evaluate file path components against ordered conditions (a → b → c/d/e) to determine team ownership using explicit rule matching. Prioritize condition a (immediate payments directory after sdk/src or tests) over subsequent conditions.

## Retrieved Lessons
- **CO-co03-h08**: Immediate payments directory after `sdk/src/` or `sdk/tests/` maps to `@example/payments`
- **ordered-path-evaluation**: Use sequential condition checking with explicit rule matching (a → b → c/d/e/f)
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth are assigned to `@example/sdk-tooling` even if they match earlier conditions

## Execution Checklist
1. **Parse file path**: Split the path into components using `/` as the delimiter
2. **Check condition a**: 
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`
   - This takes precedence over all other conditions
3. **Check condition b** (only if condition a is not met):
   - If the path starts with `sdk/tests/`, assign to `@example/quality`
4. **Check conditions c/d/e** (only if conditions a and b are not met):
   - If any directory component is `generated`, assign to `@example/sdk-tooling`
   - If any directory component is `v2`, assign to `@example/sdk-tooling`
   - If any directory component is `models`, assign to `@example/sdk-tooling`
5. **Default to core team** if none of the above conditions are met

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c/d/e)
- Avoid assuming filename relevance beyond path structure
- Verify `generated`, `v2`, or `models` conditions apply at any depth in the path
- Condition a takes precedence even if later directories contain `generated`, `v2`, or `models`

Current observations and environment feedback always override this skill.