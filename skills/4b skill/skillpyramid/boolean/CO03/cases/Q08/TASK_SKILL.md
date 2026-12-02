# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the repository's CODEOWNERS conditions in order. The first matching condition determines the team. If no condition is met, use the default team.

## Retrieved Lessons
- **CO-co03-h19**: Check for `generated`, `v2`, or `models` in the directory path first. If present, assign the team `@example/sdk-tooling`.
- **CO-co03-h01**: If the directory immediately after `sdk/src/` is `payments`, assign the team `@example/payments`.
- **CO-co03-h13**: If the path starts with `sdk/tests/` and the immediate parent directory after `sdk/tests/` is `payments`, assign the team `@example/payments`.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - For `sdk/tests/payments/...`, this is true. Assign `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - True, but condition a takes precedence.
3. **Check condition c**: Does the path contain a directory named `generated`?
   - True, but condition a is already met.
4. **Check condition d**: Does the path contain a directory named `v2`?
   - True, but condition a is already met.
5. **Check condition e**: Does the path contain a directory named `models`?
   - True, but condition a is already met.
6. **Check condition f**: Does the filename end with `.py`?
   - False (filename ends with `.ts`).

## Cautions
- Ensure the path is parsed correctly and that conditions are evaluated in the specified order.
- The default team selection should be used only when no conditions are met.
- If the path includes `generated`, `v2`, or `models` in deeper directories, these conditions may override, but they are not triggered here.
- Always prioritize condition a first. If `payments` is in the directory path, use `@example/payments` regardless of other components.