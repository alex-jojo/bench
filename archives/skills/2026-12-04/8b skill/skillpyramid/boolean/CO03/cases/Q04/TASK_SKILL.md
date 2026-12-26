# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Split the file path into components using `/` as the delimiter
2. Check conditions in strict order:
   - Condition a: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Condition b: Check if path starts with `sdk/tests/`
   - Condition c/d/e: Check if any directory component is `generated`, `v2`, or `models` at any depth
   - Default (condition f): Check if filename ends with `.py`
3. Return the first matching team label from the allowed options

## Retrieved Lessons
- Use ordered conditions (payments directory, tests prefix, SDK tooling markers) to determine ownership
- Conditions must be evaluated in sequence with no overlapping pattern assumptions
- The presence of `v2` or `models` directories at any depth triggers SDK tooling ownership

## Execution Checklist
- Split path into components: ["sdk", "src", "orders", "v2", "custom", "models", "dispatch.ts"]
- Check condition a: Path does not start with `sdk/src/payments/` or `sdk/tests/payments/`
- Check condition b: Path does not start with `sdk/tests/`
- Check condition c/d/e: Path contains "v2" directory at depth 3
- Apply team label: @example/sdk-tooling (from condition d)

## Cautions
- Assumes CODEOWNERS policy structure with explicit directory patterns
- May fail with unconventional path patterns not covered by the defined conditions
- Always verify path components match exactly with the defined patterns

Current observations and environment feedback always override this skill.