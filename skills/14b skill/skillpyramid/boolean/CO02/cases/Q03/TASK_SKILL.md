# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code Ownership Classification based on file path components and prioritized conditions

## Possible Strategies
Evaluate path components against prioritized conditions (a > b > c) to determine team ownership, using directory structure and file type as primary signals.

## Retrieved Lessons
- **path-to-team-mapping-logic**: Hierarchical evaluation of path components for team assignment. Conditions must be evaluated in strict order (a > b > c). 
- **CO-co02-h17**: Prioritization of payments directory in path analysis. Even if other conditions (like `v2` and `models`) are present, condition a takes precedence.
- **CO-co02-h02**: Use of generated directory and `.py` extension as secondary signals, but only when condition a is not met.

## Execution Checklist
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` and stop further checks.
2. **Check Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **Check Condition c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (at any depth) or the file ends with `.py`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign `@example/core`.

## Cautions
- Must strictly follow condition evaluation order (a > b > c). Higher-priority conditions override lower ones.
- `generated`, `v2`, and `models` directories only trigger condition c if no higher priority condition matches.
- Default to `@example/core` only when all conditions fail.

Current observations and environment feedback always override this skill.