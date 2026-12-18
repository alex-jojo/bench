# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions in priority order to assign the correct team.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.
3. If neither **a** nor **b** apply, check for presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, or **e**). If found, assign to `@example/sdk-tooling`.
4. If all previous conditions fail, check if the filename ends with `.py` (condition **f**). If yes, assign to `@example/core`.

## Retrieved Lessons
- **file-ownership-rules**: Prioritize checking for `payments` directories first, then `tests` directories, followed by `generated/v2/models` directories, and finally filename suffixes. Conditions are evaluated in this strict order, with no exceptions.

## Execution Checklist
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → Label: `@example/payments`  
  - If no → Proceed to condition b  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → Label: `@example/quality`  
  - If no → Proceed to condition c/d/e  
- **Check condition c/d/e**: Are any directory components `generated`, `v2`, or `models`?  
  - If yes → Label: `@example/sdk-tooling`  
  - If no → Proceed to condition f  
- **Check condition f**: Does the filename end with `.py`?  
  - If yes → Label: `@example/core`  
  - If no → Label: `@example/core` (fallback)  

## Cautions
- Conditions are evaluated in strict priority order. A `models` directory in a subpath (e.g., `sdk/src/payments/models/`) does not override higher-priority conditions like `sdk/tests/`.
- The `.ts` filename suffix in this case does not trigger the default (`@example/core`) because higher-priority conditions are met first.
- Ensure the path is split into components correctly (e.g., `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → `["sdk", "tests", "orders", "v1", "custom", "models", "dispatch.test.ts"]`).

Current observations and environment feedback always override this skill.