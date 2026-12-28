# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/core` or `@example/quality` based on deeper directory structure.
3. Else, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Else, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Else, check for a `models` directory (condition e). If true, assign `@example/core`.
6. Else, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. Else, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h01**: Delegates to the file-path-team-determination skill when the path starts with `sdk/src/payments/...`, directly assigning `@example/payments`.
- **CO-co01-h04**: Routes paths with `generated` directories to `@example/sdk-tooling`, but only if no higher-priority condition (like `sdk/src/payments/`) is met.
- **CO-co01-h20**: Assigns `@example/quality` if the path starts with `sdk/tests/`, but this path starts with `sdk/src/`, so it does not apply.
- **CO-co01-h19**: Applies when the path starts with `sdk/tests/`, which is not the case here.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/...`?  
  ✅ Yes (`sdk/src/payments/v1/...` matches condition a).  
  **Team assigned**: `@example/payments` (no further checks needed).

## Cautions
- Conditions must be evaluated in order. Condition a takes precedence over other conditions (e.g., `generated`, `v2`, `models`).
- The presence of `generated` in deeper directories does not override condition a if it is already met.
- Always verify that the path components strictly match the criteria (e.g., exact directory names, not variations like `generated_models`).
- The default team (`@example/core`) applies only if none of the conditions are met.