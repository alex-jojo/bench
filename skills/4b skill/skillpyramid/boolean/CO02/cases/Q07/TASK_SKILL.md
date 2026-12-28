# Determine Codeowners by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on directory structure and file naming conventions, prioritizing conditions in a specific order.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If condition b is false, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If conditions a and b are false, check for `generated` directory components (condition c), `v2` directory components (condition d), or `models` directory components (condition e). If any are true, assign `@example/sdk-tooling`.
4. If none of the above conditions are met, assign the default team `@example/core`.

## Retrieved Lessons
- Paths starting with `sdk/tests/` always prioritize `@example/quality` (CO-co02-h14, CO-co02-h18).
- The `payments` directory (condition a) is overridden by `sdk/tests/` (condition b) when both are present (CO-co02-h18).
- `generated` directories (condition c) map to `@example/sdk-tooling` unless condition b is true (CO-co02-h04, CO-co02-h11).
- File extensions like `.py` (condition f) are only relevant if no higher-priority conditions are met (CO-co02-h11).

## Execution Checklist
- **Check if the path starts with `sdk/tests/`**: If true, select `@example/quality`.
- **Else, check if the directory after `sdk/src/` or `sdk/tests/` is `payments`**: If true, select `@example/payments`.
- **Else, check for `generated`**, `v2`, or `models` directories at any depth: If true, select `@example/sdk-tooling`.
- **Else, default to `@example/core`**.

## Cautions
- Condition b (`sdk/tests/`) takes precedence over condition a (`payments` directory) even when both are present.
- `generated` directories do not override condition b (`sdk/tests/`) or condition a (`payments` directory).
- File extensions like `.py` are only relevant if no higher-priority conditions are met.
- Always evaluate conditions in the specified order to avoid conflicts.