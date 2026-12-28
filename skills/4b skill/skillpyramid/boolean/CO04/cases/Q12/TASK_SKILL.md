# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and naming conventions, prioritizing conditions that directly reference the "payments" module or test directory.

## Possible Strategies
1. Check if the path starts with "sdk/tests/payments/" to trigger condition **a** (payments directory after sdk/tests/).
2. If condition **a** is not met, evaluate other conditions (e.g., "generated", "v2", or "models" directories) in order of priority.
3. Use the default team if no conditions are met.

## Retrieved Lessons
- **Condition a** takes precedence over other conditions (e.g., "sdk/tests/" or "generated/models").
- Paths under "sdk/tests/payments/" consistently map to `@example/payments` when the "payments" directory is immediately after "sdk/tests/".
- The presence of "generated" or "v2" in the path does not override condition **a** if it is satisfied.

## Execution Checklist
- Check if the path starts with "sdk/tests/payments/": If yes, assign to `@example/payments`.
- If not, check for "generated" (condition c), "v2" (condition d), or "models" (condition e) in any depth.
- If none of the conditions are met, use the default team `@example/core`.

## Cautions
- Always evaluate conditions in order of priority (a > b > c > d > e).
- Verify that directory components are at any depth, not just immediate parents.
- The filename ending in `.py` (condition f) does not override condition **a** in this case.
- Current observations and environment feedback always override this skill.