# determine-team-from-test-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a test file under `sdk/tests/` directories using shared payments logic.

## Possible Strategies
1. Check if the file path starts with `sdk/tests/` (condition b).
2. If true, apply shared payments logic to determine team ownership.
3. Check for conditions a, c, d, e in the path structure.
4. If none apply, use the default team.

## Retrieved Lessons
- **CO-co02-h08**: Delegates team determination for test files under `sdk/tests/` using shared payments logic.
- **CO-co02-h15**: Uses shared payments logic to determine team based on path structure.
- **CO-co02-h18**: Applies shared logic for test files under `sdk/tests/` with versioning or generated/models components.

## Execution Checklist
- **Check path starts with `sdk/tests/`**: The file path is `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, which satisfies condition b.
- **Check conditions a, c, d, e**: 
  - Condition a (directory after `sdk/src/` or `sdk/tests/` is `payments`) is not met.
  - Condition c (directory component is `generated`) is not met.
  - Condition d (directory component is `v2`) is not met.
  - Condition e (directory component is `models`) is not met.
- **Apply default**: Since no conditions are met, the default team is used.

## Cautions
- Ensure the path starts with `sdk/tests/` to trigger the shared logic.
- If the path contains `generated`, `v2`, or `models` components, they may influence the team determination.
- The default team is determined by the shared logic's default rule, which in this case is `@example/core`.

Current observations and environment feedback always override this skill.