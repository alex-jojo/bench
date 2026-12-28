# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file based on its path structure and repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Identify directory components for overrides (generated, v2, models).
3. Apply priority conditions (a > b > c/d/e > default).

## Retrieved Lessons
- CO-co03-h10: Evaluates overrides for `sdk/tests/` paths with `generated`, `v2`, or `models` directories.
- CO-co03-h15: Delegates to `payments-module-logic` for payments-related test contexts.

## Execution Checklist
- Check if the path starts with `sdk/tests/` (condition b).
- Identify directory components: `v2`, `models`.
- Apply override rules: `v2` (d) and `models` (e) are true.
- Use `@example/core` for paths with `models` directory in `sdk/tests/`.

## Cautions
- Prioritize condition order: a > b > c/d/e > default.
- Verify directory components at all depths.
- Override rules apply only to `sdk/tests/` paths.
- Current observations and environment feedback always override this skill.