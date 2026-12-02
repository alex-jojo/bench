# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path components using a structured condition evaluation.

## Possible Strategies
Evaluate the file path against predefined conditions in order, using the first matching rule. Default fallback applies if no conditions are met.

## Retrieved Lessons
- downward-atomic-extraction-shared-part: Analyzes directory components for team determination.
- CO-co12-h02: Uses shared logic for directory component analysis.
- CO-co12-h03: Delegates team ownership determination to shared logic for path analysis.

## Execution Checklist
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, team is `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b). If true, team is `@example/quality`.
3. Check for any directory component exactly `generated` (condition c). If true, team is `@example/core`.
4. Check for any directory component exactly `v2` (condition d). If true, team is `@example/sdk-tooling`.
5. Check for any directory component exactly `models` (condition e). If true, team is `@example/core`.
6. If none of the above, use the default team `@example/core`.

## Cautions
- Assumes path structure consistency; overrides with environment feedback if applicable.
- Conditions are evaluated in the specified order.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.