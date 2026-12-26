# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on CODEOWNERS rules, prioritizing the payments module override, then test directories, and finally generated/models directories.

## Possible Strategies
Evaluate path components in priority order: check for payments module override first, then test directories, then generated/models directories, defaulting to core if no rules match.

## Retrieved Lessons
- **sdk-path-to-payments-team**: Maps paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments`.
- **CO-co07-h06**: Assigns `@example/quality` to test files not in the payments module under `sdk/tests/`.
- **CO-co07-h08**: Assigns `@example/payments` to test files in `sdk/tests/` containing `generated`, `models`, or `v2` directories.

## Execution Checklist
1. **Check for payments module override**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.
2. **Check for test directories**: If the path starts with `sdk/tests/` and does not match the payments module, proceed to the next check.
3. **Check for generated/models/v2 directories**: If the path contains `generated`, `models`, or `v2` at any depth, assign `@example/payments`.
4. **Default to core**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Follow strict evaluation order: payments module override > test directories > generated/models directories.
- Generated/models directories at any depth may trigger specific rules.
- Test files with `.py` extensions may require additional checks, but the filename extension alone does not determine team ownership.

Current observations and environment feedback always override this skill.