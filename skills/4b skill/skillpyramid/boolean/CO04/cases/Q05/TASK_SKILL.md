# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve the team ownership for a file path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Split the path into components and check against conditions in order: a (payments directory), b (sdk/tests/ prefix), c (generated directory), d (v2 directory), e (models directory), and default.
2. Apply the first matching condition or use the default if none apply.

## Retrieved Lessons
- **Condition b (sdk/tests/)**: Maps to `@example/sdk-tooling` when true. (CO-co04-h19, CO-co04-h08)
- **Condition c (generated directory)**: Maps to `@example/sdk-tooling` but only if earlier conditions (like b) are false. (CO-co04-h17, CO-co04-h06)
- **Condition a (payments directory)**: Maps to `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. (CO-co04-h09)

## Execution Checklist
1. Split the path into components.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
4. If condition b is false, check for a `generated` directory component (condition c). If true, assign `@example/sdk-tooling`.
5. If condition c is false, check for a `v2` directory (condition d) or `models` directory (condition e). If true, assign respective teams.
6. If none of the conditions are met, use the default team `@example/core`.

## Cautions
- Conditions are checked in strict order: a → b → c → d → e. Later conditions do not override earlier ones unless explicitly stated.
- The presence of `generated` in the path does not override condition b if it is true.
- The filename ending in `.py` (condition f) does not influence team selection.