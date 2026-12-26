# File Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path structure using the repository's CODEOWNERS policy.

## Possible Strategies
1. Parse the file path into components.
2. Check for conditions in order: a → b → c/d/e → f.
3. Apply the first matching condition or default if none apply.

## Retrieved Lessons
- **Condition c (generated):** If a directory component is exactly `generated`, the team is `@example/sdk-tooling` (CO-co03-h06).
- **Condition e (models):** If a directory component is exactly `models`, the team is `@example/core` (CO-co03-h05).
- **Condition d (v2):** If a directory component is exactly `v2`, the team is `@example/quality` (CO-co03-h07).

## Execution Checklist
1. Split the path into components: `["sdk", "src", "orders", "v1", "generated", "models", "dispatch.py"]`.
2. Check condition a: The directory after `sdk/src/` is `orders` → not `payments` → false.
3. Check condition b: Path starts with `sdk/tests/` → false.
4. Check condition c: Directory `generated` exists → true. Assign team `@example/sdk-tooling`.
5. If condition c is true, skip further checks. 

## Cautions
- Conditions are evaluated in strict order (a → b → c/d/e → f).
- Ensure the path is parsed correctly and conditions are checked in the specified order.
- Avoid assuming conditions not explicitly stated in the rules.
- The presence of `generated` takes precedence over `models` or `v2` in this path.