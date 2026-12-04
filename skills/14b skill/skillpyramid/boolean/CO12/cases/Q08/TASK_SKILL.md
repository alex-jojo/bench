# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file path in a repository using CODEOWNERS rules.

## Possible Strategies
Evaluate path components against ordered conditions (b AND (c/d/e) > a > f) to determine team ownership, prioritizing the first matching condition.

## Retrieved Lessons
- **CO-co12-h08**: Paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models` directories at any depth map to `@example/core`.
- **CO-co12-h17**: When `models` (condition e) is present alongside `payments` (condition a), `models` takes precedence.
- **CO-co12-h05**: Confirmed that `sdk/tests/payments/...` with `v2`/`models` maps to `@example/core`.

## Execution Checklist
1. **Check condition b AND (c/d/e)**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, assign `@example/core`.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check condition f**: If the filename ends with `.py`, assign `@example/sdk-tooling`.
4. **Default**: If none apply, assign `@example/quality`.

## Cautions
- Strictly follow condition evaluation order: `b AND (c/d/e)` > `a` > `f`.
- Ignore later directory names named `payments` after initial match.
- Correctly interpret any depth directory matches for `generated`, `v2`, and `models`.

Current observations and environment feedback always override this skill.