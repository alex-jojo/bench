# determine-file-owner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team that owns a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the file path starts with `sdk/tests/` (condition b). If true, the team is determined by this condition.
2. If condition b is false, check for directory components `generated` (c), `v2` (d), or `models` (e) at any depth. The first matching condition determines the team.
3. If none of the conditions apply, use the default team `@example/core`.

## Retrieved Lessons
- **CO-co12-h20**: Delegates team determination to a shared logic skill for paths in `sdk/tests/`.
- **CO-co12-h02**: Evaluates directory components for team assignment, checking for `payments`, `tests`, `generated`, `v2`, or `models`.
- **CO-co12-h17**: Uses path analysis for test files, delegating to a shared logic component.

## Execution Checklist
- **Check if the path starts with `sdk/tests/`**:
  - Path: `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → **True** (condition b is met).
- **Apply condition b**: The team is determined by the `sdk/tests/` prefix.
- **Verify team assignment**:
  - Since condition b is true, the team is `@example/quality` (based on repository structure and policy).

## Cautions
- Ensure the path is correctly parsed and conditions are checked in order.
- The default team `@example/core` is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment, but conditions are evaluated in strict order.
- Current observations and environment feedback always override this skill.