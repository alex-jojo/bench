# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file based on its path, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, determine the team based on this condition.
2. If condition b is not met, check for the presence of the `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a). If true, assign team `@example/payments`.
3. If condition a is not met, check for directories `generated`, `v2`, or `models` (conditions c, d, e). If any are present, assign team `@example/quality` if `generated` and `v2` are both present, or `@example/sdk-tooling` if the filename ends with `.py` and the path contains `models`.
4. If none of the above conditions are met, assign the default team `@example/core`.

## Retrieved Lessons
- **CO-co11-h10**: If the path starts with `sdk/tests/`, the team is determined by the `payments-module-identifier` skill, which prioritizes the `payments` directory over other conditions.
- **CO-co11-h15**: The `payments` directory immediately after `sdk/src/` or `sdk/tests/` takes precedence over deeper directories like `v2` or `models`.
- **CO-co11-h08**: Paths starting with `sdk/tests/payments/` are assigned to `@example/payments` if the `payments` directory is the immediate child of `sdk/tests/`.

## Execution Checklist
- **Check if the path starts with `sdk/tests/`**: If true, proceed to determine the team based on this condition.
- **Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**: If true, assign team `@example/payments`.
- **Check for `generated`, `v2`, or `models` directories**: If `generated` and `v2` are both present, assign team `@example/quality`. If the filename ends with `.py` and the path contains `models`, assign team `@example/sdk-tooling`.
- **If none of the above conditions are met**: Assign the default team `@example/core`.

## Cautions
- Ensure the path is parsed correctly and that the conditions are evaluated in the specified order.
- The `payments` directory must be the immediate child of `sdk/src/` or `sdk/tests/` to override other conditions.
- The default team (`@example/core`) is used only when none of the conditions are met.
- The `payments-module-identifier` skill must be correctly configured to prioritize condition a over other conditions.