# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the repository using ordered condition evaluation.

## Possible Strategies
Evaluate path conditions in sequence: check for immediate `payments` directory (condition a), then test directories (condition b), then check for `generated`/`v2`/`models` at any depth (conditions c/d/e), and finally default to core.

## Retrieved Lessons
- **CO-co03-h08**: Condition a maps to `@example/payments` when the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`.
- **CO-co03-h02**: Paths with `v2` require ordered evaluation to ensure correct team assignment.
- **co-co03-h20**: Default to `@example/core` if no conditions match, but respect override rules for `generated`/`v2`/`models`.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`? If yes, assign to `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/`? If yes, proceed to check for `generated`/`v2`/`models` at any depth.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth? If yes, assign to `@example/sdk-tooling` (override condition b).
4. **Check condition f**: Does the filename end with `.py`? If yes, assign to `@example/sdk-tooling`.
5. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Strictly follow evaluation order: a → b → c/d/e/f.
- Override condition b with `generated`/`v2`/`models` at any depth.
- Avoid assuming team mappings not explicitly defined in the rules.

Current observations and environment feedback always override this skill.