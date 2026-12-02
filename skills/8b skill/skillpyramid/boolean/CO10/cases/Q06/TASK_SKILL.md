# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - this takes priority over payments directory detection
2. If condition b is met, use the shared logic that maps test files to @example/quality
3. If condition b is not met, check for payments directory (condition a)
4. If no specific conditions match, default to @example/core

## Retrieved Lessons
- Test files in `sdk/tests/` directories (condition b) override payments directory detection
- Paths starting with `sdk/tests/payments/` require prioritizing condition b over condition a
- Generated directories (condition c), v2 (d), and models (e) are secondary checks
- .test files trigger quality team assignment when no higher-priority conditions apply

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If true, assign to @example/quality
- If false, check if payments directory exists after sdk/src/sdk/tests (condition a)
- If true, assign to @example/payments
- If no conditions match, default to @example/core

## Cautions
- Condition b (tests directory) takes priority over condition a (payments directory)
- Generated directories may trigger additional checks but are secondary
- Filename extensions (condition f) are not used for team assignment
- Nested payments directories are not considered for team assignment

Current observations and environment feedback always override this skill.