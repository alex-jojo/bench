# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on CODEOWNERS policy using ordered conditions and directory structure analysis.

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) to determine team ownership using directory structure and file metadata. Prioritize condition a (payments module check) first, then condition b (test suite check), then conditions c/d/e (generated/v2/models directories).

## Retrieved Lessons
- CO-co04-h10: File path components (payments, generated, models, v2) directly correlate with team assignments. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments` regardless of deeper directories.
- CO-co04-h03: Directory depth and component presence (generated/models) influence ownership decisions, but condition b (path starts with `sdk/tests/`) takes precedence over other conditions if condition a is false.
- CO-co04-h09: Test file extensions (test.ts) and refund-related files map to specific teams, but condition a (payments module check) overrides other conditions when satisfied.

## Execution Checklist
1. **Parse file path**: Split the path on `/` to identify components.
2. **Check condition a**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments` and stop further checks.
3. **Check condition b**: If condition a is false, check if the path starts with `sdk/tests/`. If true, assign `@example/quality`.
4. **Check conditions c/d/e**: If neither a nor b is true, look for any occurrence of `generated`, `v2`, or `models` in the path. If found, assign `@example/sdk-tooling`.
5. **Default assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Condition order matters (a > b > c/d/e). Always check condition a first, as it takes precedence.
- File extensions (like `.ts`) may influence team assignment indirectly but are not directly used in the conditions.
- Default team assignment requires fallback logic if all conditions fail, but this should only be used as a last resort.
- Ensure that deeper directories (e.g., `v2`, `generated`, `models`) do not override condition a when it is satisfied.

Current observations and environment feedback always override this skill.