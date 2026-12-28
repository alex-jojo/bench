# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on the repository's CODEOWNERS policy by evaluating directory structure and filename rules.

## Possible Strategies
1. Split the path into components and check conditions in order: a → b → c/d/e → default.
2. Use the first matching condition to determine the team.
3. If no conditions are met, use the default team.

## Retrieved Lessons
- **Condition a** (payments directory after `sdk/src/` or `sdk/tests/`) takes precedence over other conditions if met.
- **Condition b** (path starts with `sdk/tests/`) overrides condition a if both are true.
- **Condition c** (directory component is `generated`) maps to `@example/sdk-tooling` if not overridden by earlier conditions.
- **Condition f** (filename ends with `.py`) is part of the third condition group but does not override directory structure unless explicitly stated.

## Execution Checklist
1. Split the path into components.
2. Check if condition a is met (directory after `sdk/src/` or `sdk/tests/` is `payments`).
   - If true, team is `@example/payments`.
3. If condition a is false, check if condition b is met (path starts with `sdk/tests/`).
   - If true, team is `@example/quality`.
4. If conditions a and b are false, check if any of c, d, or e are met (directories `generated`, `v2`, or `models`).
   - If true, team is `@example/sdk-tooling`.
5. If none of the above, use the default team `@example/core`.

## Cautions
- Conditions are evaluated in strict order: a → b → c/d/e → default.
- File extensions (e.g., `.py`) do not override directory structure unless explicitly stated in the rules.
- Always prioritize condition a if the path starts with `sdk/src/payments/`.
- For paths in `sdk/tests/`, condition b takes precedence over condition a.