# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically apply path interpretation rules to assign the correct team based on file path structure.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/core` or `@example/quality` based on deeper directory structure.
3. Else, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Else, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Else, check for a `models` directory (condition e). If true, assign `@example/core`.
6. Else, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. Else, default to `@example/core`.

## Retrieved Lessons
- **CO-co01-h04**: When a `generated` directory exists, the team is `@example/sdk-tooling`.
- **CO-co01-h09**: Paths starting with `sdk/tests/` are assigned to `@example/quality` or `@example/core` based on deeper structure.
- **CO-co01-h19**: Follows the same condition order as the framework, with explicit rules for `generated` and `sdk/tests/` paths.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/...`?  
  (Path: `sdk/src/orders/v1/generated/models/dispatch.py` → **No**)
- **Check condition b**: Does the path start with `sdk/tests/`?  
  (Path: `sdk/src/...` → **No**)
- **Check condition c**: Does the path contain a `generated` directory?  
  (Path: `sdk/src/orders/v1/generated/...` → **Yes** → Assign `@example/sdk-tooling`)

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- The presence of `generated` at any depth triggers `@example/sdk-tooling` immediately.
- If `generated` and `models` both exist (e.g., `generated/models/...`), condition c takes precedence over e.
- The default (`@example/core`) applies only when none of the conditions are met.