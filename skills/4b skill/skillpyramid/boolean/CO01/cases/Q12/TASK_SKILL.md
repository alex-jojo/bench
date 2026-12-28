# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path meets condition a (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, evaluate deeper directories for conditions c, d, e, or f.
3. If not, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. If not, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. If not, check for a `models` directory (condition e). If true, assign `@example/core`.
6. If not, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If none match, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h20**: Path starting with `sdk/tests/` (condition b) maps to `@example/quality` if deeper directories meet criteria.
- **CO-co01-h09**: Delegates `sdk/tests/` paths to the file path analysis skill for structured evaluation.
- **CO-co01-h19**: Evaluates conditions in strict order, prioritizing `sdk/tests/` paths for team assignment.
- **file-path-team-determination**: Core logic for condition-based team assignment.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/...` or `sdk/tests/payments/...`? If yes, assign `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, evaluate deeper directories for conditions c, d, e, or f.
- **Check condition c**: Does the path contain a `generated` directory at any depth? If yes, assign `@example/sdk-tooling`.
- **Check condition d**: Does the path contain a `v2` directory at any depth? If yes, assign `@example/core`.
- **Check condition e**: Does the path contain a `models` directory at any depth? If yes, assign `@example/core`.
- **Check condition f**: Does the filename end with `.py`? If yes, assign `@example/core`.
- **Default**: If none of the conditions are met, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default team (`@example/core`) applies only if none of the conditions are met.
- Current observations and environment feedback always override this skill.
- For paths starting with `sdk/tests/payments/...`, condition a takes precedence over condition b.