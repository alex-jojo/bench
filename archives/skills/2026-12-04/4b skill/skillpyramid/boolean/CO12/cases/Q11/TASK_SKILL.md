# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team that owns a file path based on directory structure and naming conventions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. Check for presence of `generated`, `v2`, or `models` directories (conditions c, d, e).
4. Check if the filename ends with `.py` (condition f).

## Retrieved Lessons
- **CO-co12-h20**: Paths in `sdk/tests/` are evaluated using shared logic for team determination.
- **CO-co12-h17**: Test files with `models` or `v2` in the path are assigned to `@example/sdk-tooling`.
- **CO-co12-h07**: Paths in `sdk/tests/payments/` are assigned to `@example/payments`.

## Execution Checklist
1. **Check condition b**: The path starts with `sdk/tests/` (true for this file).
2. **Check condition a**: The directory after `sdk/tests/` is `orders` (not `payments` → false).
3. **Check condition d**: The path contains `v2` (true).
4. **Check condition e**: The path contains `models` (true).
5. **Check condition f**: The filename ends with `.ts` (false).

Since condition b is true, the team is determined by the `sdk/tests/` directory. However, the presence of `v2` and `models` in the path (conditions d and e) suggests a potential conflict. The shared logic skill prioritizes conditions in order, so condition b takes precedence. However, based on the retrieved skill **CO-co12-h17**, test files with `models` or `v2` are assigned to `@example/sdk-tooling`.

## Cautions
- Conditions are evaluated in strict order. Ensure no conflicting conditions override earlier matches.
- The presence of `v2` or `models` in the path may influence the team assignment, but condition b takes precedence if true.
- Always verify the final team assignment against the repository's CODEOWNERS policy.