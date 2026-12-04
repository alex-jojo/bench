# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS rules, using conditions a, b, and (c/d/e + f) in order.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check if any directory component is `generated`, `v2`, or `models` **and** the filename ends with `.py` (conditions c/d/e + f).
4. If none of the above, use the default `@example/core`.

## Retrieved Lessons
- **CO-co12-h10**: Paths starting with `sdk/tests/` map to `@example/sdk-tooling`, but this is overridden if `generated`, `v2`, or `models` are present (CO-co12-h08).
- **CO-co12-h08**: If a path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core`.
- **CO-co12-h19**: Presence of `generated`, `v2`, or `models` (conditions c/d/e) maps to `@example/core`, overriding `@example/sdk-tooling`.

## Execution Checklist
1. **Check Condition a**: Split the path into components. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/`, check if any of `generated`, `v2`, or `models` are present at any depth (conditions c/d/e). If yes, assign to `@example/core`. If not, assign to `@example/sdk-tooling`.
3. **Check Condition c/d/e + f**: If the path does not start with `sdk/tests/`, check if any directory component is `generated`, `v2`, or `models` and the filename ends with `.py`. If true, assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Strictly follow the evaluation order: a → b → (c/d/e + f). Do not skip conditions.
- `@example/core` is the fallback for all unmet conditions, but retrieved skills suggest it may override `@example/sdk-tooling` when `generated`, `v2`, or `models` are present.
- Avoid assuming mappings not explicitly defined in the rules or retrieved skills.

Current observations and environment feedback always override this skill.