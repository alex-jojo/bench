# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code Ownership Assignment based on file path analysis

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if payments module is directly under `sdk/src/` or `sdk/tests/`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories (at any depth) combined with `.py` files
4. Default to `@example/core` if none match

## Retrieved Lessons
- **path-to-team-mapping-logic**: Provides hierarchical evaluation framework where conditions must be evaluated in strict order (a > b > c/d/e/f)
- **CO-co02-h03**: Confirms that paths starting with `sdk/tests/` are assigned to `@example/quality` even if they contain `models` or `generated` directories
- **CO-co02-h10**: Validates that paths starting with `sdk/tests/` should be assigned to `@example/quality` unless explicitly overridden by `payments` condition
- **CO-co02-h19**: Clarifies that `models` directory alone (without `.py` extension) does not trigger `@example/sdk-tooling`

## Execution Checklist
1. **Parse the file path** into components: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`
2. **Check Condition a**: 
   - Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - `sdk/tests/orders/` → No (directory is `orders`)
3. **Check Condition b**:
   - Does the path start with `sdk/tests/`?
   - Yes → Assign `@example/quality` (this takes precedence)
4. **Check Condition c/d/e/f** (only if condition b is false):
   - Does any directory component match `generated`, `v2`, or `models`?
   - Yes (`models` is present) but condition b was true, so this step is skipped
5. **Default**:
   - Only if no conditions a-b-c/d/e/f are met → Not applicable here

## Cautions
- Strictly follow evaluation order: a > b > c/d/e/f
- Confirm filename extension matches `.py` for condition 3
- Ensure directory depth doesn't invalidate condition a (only immediate child of `sdk/src/` or `sdk/tests/` matters for condition a)
- Historical submissions may show inconsistencies (e.g., CO-co02-h03), but the rules prioritize condition b over c/d/e/f

Current observations and environment feedback always override this skill.