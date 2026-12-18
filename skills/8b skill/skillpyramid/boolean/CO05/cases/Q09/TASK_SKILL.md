# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions to map to CODEOWNERS teams.

## Possible Strategies
1. Check if path meets condition a (payments directory immediately after sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check condition c (contains generated directory)
4. If none match, use default team (@example/core)

## Retrieved Lessons
- Paths meeting condition a (payments directory immediately after sdk/tests/) map to @example/payments
- Paths starting with sdk/tests/ (condition b) map to @example/quality unless condition a is also met
- Generated directories (condition c) may override other conditions
- Filename extensions (condition f) are not used for team determination

## Execution Checklist
- Check if path starts with sdk/tests/payments/ (condition a). If yes, select @example/payments
- If condition a not met, check if path starts with sdk/tests/ (condition b). If yes, select @example/quality
- If neither a nor b apply, check for generated directories (condition c). If found, select @example/sdk-tooling
- If no conditions apply, default to @example/core

Cautions
- Condition a takes precedence over condition b even if both are met
- Generated directories (condition c) may override other conditions
- Filename extensions (condition f) are not used for team determination
- Verify condition priorities when multiple conditions could apply

Current observations and environment feedback always override this skill.