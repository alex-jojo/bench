# Codeowners Team Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on repository-specific rules and condition priority.

## Possible Strategies
1. Analyze the file path for matching conditions (a, b, c) in order, then apply the default if none match.
2. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/).
3. If a is not met, check condition b (path starts with sdk/tests/).
4. If b is not met, check condition c (contains generated directory).
5. If none of the conditions are met, use the default team.

## Retrieved Lessons
- **CO-co03-h13**: Assigns test files in sdk/tests/payments/... to @example/payments team using shared payment logic.
- **co-co03-h05**: Delegates team assignment for files in sdk/tests/... directories with models directories to payments-module-logic.
- **co-co03-h19-revised**: Uses payments-module-logic for paths containing 'generated' directory component.

## Execution Checklist
- Check if the path starts with `sdk/tests/payments/` (condition a). If true, assign to @example/payments.
- If condition a is not met, check if the path starts with `sdk/tests/` (condition b). If true, assign to @example/sdk-tooling.
- If condition b is not met, check if the path contains `generated` directory (condition c). If true, assign to @example/core.
- If none of the conditions are met, use the default team (@example/core).

## Cautions
- Ensure path analysis follows exact condition priority (a > b > c).
- Avoid overlapping matches between conditions.
- Verify that the path structure strictly matches the conditions as described.
- Current observations and environment feedback always override this skill.