# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using predefined conditions.

## Possible Strategies
1. Split the file path into components.
2. Check each condition in order (a > b > c > d > e > f).
3. Apply the first true condition or default.

## Retrieved Lessons
- **path-based-team-assignment**: Evaluates path components against conditions.
- **CO-co09-h03**: Assigns teams to test files in SDK directories.
- **CO-co09-h09**: Delegates path-based team assignment for SDK test files.

## Execution Checklist
1. Split the path into components: `["sdk", "tests", "orders", "v2", "custom", "codecs", "test_dispatch_codec.py"]`.
2. Check condition **a**: Directory after `sdk/tests/` is `orders` → not `payments` → false.
3. Check condition **b**: Path starts with `sdk/tests/` → true → assign team based on this condition.
4. Use **@example/quality** for files in `sdk/tests/` directories.

## Cautions
- Conditions must be evaluated in strict order.
- "payments" directory must be immediately after `sdk/src/` or `sdk/tests/`.
- "generated", "v2", and "models" can occur at any depth.
- Filename extensions are secondary to directory structure.
- If condition **b** is true, prioritize it over other conditions.

Current observations and environment feedback always override this skill.