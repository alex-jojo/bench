# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on directory structure and predefined conditions.

## Possible Strategies
1. Check if the path meets condition a (directory after `sdk/src/` is `payments`).
2. If not, check condition b (path starts with `sdk/tests/`).
3. If not, check condition c (directory component is `generated`).
4. If not, check condition d (directory component is `v2`).
5. If not, check condition e (directory component is `models`).
6. If none of the above, use the default team.

## Retrieved Lessons
- **CO-co03-h08**: The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition a first, mapping to `@example/payments`.
- **CO-co03-h19**: The path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` satisfies condition c (generated) and d (v2), mapping to `@example/sdk-tooling`.
- **CO-co03-h20**: The path `sdk/src/payments/v1/generated/codecs/refund_codec.py` satisfies condition a first, mapping to `@example/payments`.

## Execution Checklist
1. Split the path into components starting from `sdk/src/` or `sdk/tests/`.
2. Check if the immediate directory after `sdk/src/` is `payments` (condition a). If true, assign `@example/payments`.
3. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
4. If not, check for any directory component that is `generated` (condition c), `v2` (d), or `models` (e). If found, assign `@example/sdk-tooling` or `@example/core` based on the first matching condition.
5. If none of the above, assign the default team `@example/core`.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e). Later conditions do not override earlier ones unless the earlier ones are false.
- Ensure the path is parsed correctly, especially when multiple conditions might apply.
- The presence of `generated`, `v2`, or `models` in the path does not override condition a if it is met first.