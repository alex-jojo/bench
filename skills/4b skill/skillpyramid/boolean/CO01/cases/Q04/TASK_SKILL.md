# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality` based on deeper directory structure.
2. If condition b is not met, check for `v2` directory (condition d). If true, assign `@example/core`.
3. If condition d is not met, check for `models` directory (condition e). If true, assign `@example/core`.
4. If none of the above, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
5. If all conditions are false, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h20**: When the path starts with `sdk/tests/`, the team is `@example/quality` (e.g., `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`).
- **CO-co01-h19**: Path starting with `sdk/tests/` maps to `@example/quality` via condition b, overriding other conditions.
- **CO-co01-h09**: Delegates to the file-path-team-determination skill for paths starting with `sdk/tests/`.

## Execution Checklist
- Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
- If not, check for `v2` directory (condition d). If true, assign `@example/core`.
- If not, check for `models` directory (condition e). If true, assign `@example/core`.
- If not, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
- If all conditions are false, default to `@example/core`.

## Cautions
- Conditions must be checked in strict order (a > b > c > d > e > f).
- The default team (`@example/core`) applies only when none of the conditions are met.
- Ensure the path is split correctly and that directory components are checked at any depth.
- Current observations and environment feedback always override this skill.