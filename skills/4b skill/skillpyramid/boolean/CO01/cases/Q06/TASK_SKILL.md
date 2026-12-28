# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a) → team @example/payments.
2. Check if the path starts with `sdk/tests/` (condition b) → team @example/quality.
3. Check if any directory component is `generated` (condition c) → team @example/sdk-tooling.
4. Check if any directory component is `v2` (condition d) → team @example/core.
5. Check if any directory component is `models` (condition e) → team @example/core.
6. Check if the filename ends with `.py` (condition f) → team @example/core.

## Retrieved Lessons
- **CO-co01-h20**: The path `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` satisfies condition b (starts with `sdk/tests/`) → team @example/quality.
- **CO-co01-h09**: Determines team ownership for paths starting with `sdk/tests/` using the file path analysis skill.
- **file-path-team-determination**: A skill to determine team ownership based on file path analysis using specified conditions.

## Execution Checklist
1. Split the path into components.
2. Check if the directory immediately after `sdk/src/` is `payments` → if true, return @example/payments.
3. Check if the path starts with `sdk/tests/` → if true, return @example/quality.
4. Check if any directory component is `generated` → if true, return @example/sdk-tooling.
5. Check if any directory component is `v2` → if true, return @example/core.
6. Check if any directory component is `models` → if true, return @example/core.
7. Check if the filename ends with `.py` → if true, return @example/core.

## Cautions
- Ensure the path is split correctly and all components are checked at any depth.
- If none of the conditions are met, default to @example/core.
- Always verify the environment feedback overrides any predefined rules.