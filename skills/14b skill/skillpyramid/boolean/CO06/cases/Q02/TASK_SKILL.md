# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on predefined hierarchical conditions, ensuring consistent and predictable outcomes across the codebase.

## Possible Strategies
Evaluate the file path against ordered conditions (a > b > c/d/e > f) and map to team labels using strict hierarchical checks. Prioritize the presence of `sdk/tests/` prefix (condition b) unless overridden by higher-priority conditions.

## Retrieved Lessons
- **hierarchical-path-evaluation**: Strict hierarchical evaluation of path conditions ensures consistent outcomes.
- **CO-co06-h08**: Paths starting with `sdk/tests/` map to `@example/core` even if they contain `models` or `v2` directories.
- **CO-co06-h12**: Presence of `v2` in paths under `sdk/src/` may map to `@example/payments`, but this does not apply to `sdk/tests/` paths.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`? If yes, assign `@example/core`.
3. **Check Conditions c/d/e**: If none of the above apply, check for presence of `generated`, `v2`, or `models` directories at any depth:
   - If all three (`generated`, `v2`, and `models`) are present, assign `@example/core`.
   - If only `generated`, `v2`, or `models` are present, assign `@example/sdk-tooling`.
4. **Check Condition f**: If none of the above apply and the filename ends with `.py`, assign `@example/sdk-tooling`.
5. **Default**: If no conditions match, assign `@example/core`.

## Cautions
- Ensure condition evaluation order is strictly followed (a > b > c/d/e > f).
- Do not assume that `sdk/tests/` paths automatically map to `@example/quality` without checking earlier conditions.
- Avoid conflating directory depth with condition priority (e.g., `models` in a deeper directory still satisfies condition e).

Current observations and environment feedback always override this skill.