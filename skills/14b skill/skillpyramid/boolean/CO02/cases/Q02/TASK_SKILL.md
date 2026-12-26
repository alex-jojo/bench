# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code ownership detection based on file path components and prioritized conditions

## Possible Strategies
Evaluate path components against prioritized conditions (a > b > c/d/e/f) to assign ownership, defaulting to core team if no conditions match.

## Retrieved Lessons
- From `path-to-team-mapping-logic`: Conditions must be evaluated in strict order (a > b > c/d/e/f). If a path starts with `sdk/tests/` (condition b), assign `@example/quality` unless a higher-priority condition applies.
- From `CO-co02-h10`: Paths starting with `sdk/tests/` should default to `@example/quality` unless a deeper directory (e.g., `payments`) explicitly overrides it.
- From `CO-co02-h03`: If a path starts with `sdk/tests/` and contains `generated`, it maps to `@example/payments`, but this does not apply here as the path does not contain `generated`.

## Execution Checklist
1. **Check Condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - For path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`: No, the immediate directory after `sdk/tests/` is `orders`.

2. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - Yes, this path starts with `sdk/tests/`, so assign `@example/quality` unless a higher-priority condition applies.

3. **Check Conditions c/d/e/f**: Does the path contain `generated`, `v2`, or `models` at any depth, or does the filename end with `.py`?  
   - The path contains `v1` but not `generated`, `v2`, or `models`. The filename ends with `.py`, which would trigger `@example/sdk-tooling` if condition b were not met. However, since condition b is true, this step is skipped.

4. **Default**: If none of the above conditions apply, assign `@example/core`.  
   - Not applicable here as condition b is true.

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e/f). Do not skip higher-priority conditions.
- Avoid assuming team mappings not explicitly defined by conditions.
- The default team (`@example/core`) may not align with actual organizational structure if conditions are not explicitly met.

Current observations and environment feedback always override this skill.