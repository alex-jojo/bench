# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path matches condition a (payments directory in sdk/src or sdk/tests)
2. If not, check if the path starts with sdk/tests/ (condition b)
3. If neither, check for generated/v2/models directories (conditions c/d/e)
4. If none apply, default to @example/core

## Retrieved Lessons
- Condition a takes precedence over condition b for paths containing "payments"
- Test files in sdk/tests/ directories default to @example/quality unless condition a applies
- Generated/v2/models directories map to @example/sdk-tooling unless higher-priority conditions apply
- .py files follow the same priority logic as other files

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
  - If yes → @example/payments
- If condition a fails, check if path starts with sdk/tests/ (condition b)
  - If yes → @example/quality
- If conditions a/b fail, check for generated/v2/models directories (conditions c/d/e)
  - If found → @example/sdk-tooling
- If all conditions fail → @example/core

## Cautions
- Condition order is critical: a > b > c/d/e > f
- .py files follow the same priority logic as other files
- Generated/v2/models directories only override if no higher-priority conditions apply
- Default applies only if all conditions fail

Current observations and environment feedback always override this skill.