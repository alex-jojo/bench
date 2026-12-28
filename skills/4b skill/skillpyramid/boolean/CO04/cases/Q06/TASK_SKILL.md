# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team owner for a file path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components and check each condition in order (a → b → c → d → e).
2. Apply condition a first: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
3. If condition a is satisfied, assign the team `@example/payments`.
4. If condition a is not satisfied, check condition b (path starts with `sdk/tests/`).
5. If condition b is satisfied, assign the team `@example/quality`.
6. If neither a nor b is satisfied, check for `generated`, `v2`, or `models` directories in ancestor paths.
7. If none of the conditions apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co04-h09**: Condition a takes precedence over other conditions. A path starting with `sdk/tests/payments/` satisfies condition a and maps to `@example/payments`.
- **CO-co04-h11**: The path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` satisfies condition a, directly assigning the team `@example/payments`.
- **CO-co04-h20**: `generated` directories (condition c) are evaluated after a and b. However, condition a is prioritized and overrides other conditions.

## Execution Checklist
1. Split the path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.ts`.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). Yes, `payments` is the immediate directory after `sdk/src/`.
3. Assign team `@example/payments` because condition a is satisfied. No further conditions need to be checked.

## Cautions
- Conditions must be evaluated in strict order. Condition a always takes precedence over conditions b, c, d, and e.
- The presence of `generated` or other directory components (e.g., `v2`, `models`) does not override condition a if it is satisfied.
- Filename checks (e.g., `.py`) are only relevant for condition f, which is not applicable here.
- Always prioritize condition a when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.

Current observations and environment feedback always override this skill.