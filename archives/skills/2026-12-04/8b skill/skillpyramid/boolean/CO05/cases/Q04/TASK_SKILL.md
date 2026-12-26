# Determine Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions against CODEOWNERS policy

## Possible Strategies
1. Check if path matches condition a (payments directory)
2. Check if path matches condition b (starts with sdk/tests/)
3. Check if path contains generated/v2/models directories
4. Default to core if no conditions match

## Retrieved Lessons
- Paths with 'payments' directory after sdk/src/ or sdk/tests/ (condition a) map to @example/payments
- Paths starting with sdk/tests/ (condition b) map to @example/quality
- Paths containing generated/v2/models directories (conditions c/d/e) map to @example/sdk-tooling
- Default to @example/core for paths that don't meet any conditions

## Execution Checklist
- Split path into components
- Check if directory immediately after sdk/src/ or sdk/tests/ is 'payments' (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If not, check for any directory components equal to 'generated', 'v2', or 'models' (conditions c/d/e)
- If none match, default to @example/core

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c/d/e)
- Generated/v2/models components only override if no higher-priority conditions match
- Default to @example/core for paths that don't meet any conditions
- Always verify against the current observation and environment feedback

Current observations and environment feedback always override this skill.