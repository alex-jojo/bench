# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path patterns using prioritized condition evaluation.

## Possible Strategies
1. Check if path matches condition a (payments directory in sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check for generated/v2/models directories (conditions c/d/e)
4. Default to .py files (condition f)

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) always map to @example/payments
- The payments directory takes priority over other conditions
- Generated/v2/models directories (conditions c/d/e) only override when higher-priority conditions fail
- .py files default to @example/sdk-tooling unless overridden by higher-priority conditions

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
  - If yes → select @example/payments
- If not, check if path starts with `sdk/tests/` (condition b)
  - If yes → select @example/quality
- If not, check for any directory named generated/v2/models at any depth (conditions c/d/e)
  - If yes → select @example/sdk-tooling
- If none apply and file ends with .py (condition f)
  - Select @example/sdk-tooling
- Default to @example/core for unclassified paths

## Cautions
- Conditions are evaluated in strict priority order (a > b > c/d/e > f)
- The payments directory takes precedence even if other conditions like models/v2 are present
- .py files default to @example/sdk-tooling unless overridden by higher-priority conditions
- Avoid assuming nested payments directories - only the immediate directory after sdk/src/ or sdk/tests/ matters

Current observations and environment feedback always override this skill.