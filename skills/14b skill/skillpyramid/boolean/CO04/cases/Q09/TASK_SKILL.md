# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in a repository based on path patterns and historical feedback.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e/f) to determine team ownership, prioritizing directory structure over filename extensions. Use historical trajectories to resolve ambiguities.

## Retrieved Lessons
- CO-co04-h03: Paths starting with `sdk/tests/` map to `@example/quality` (confirmed by trajectory H03).
- CO-co04-h19: Paths with `sdk/tests/` and `.py` files map to `@example/sdk-tooling` (trajectory H19).
- CO-co04-h18: Paths with `v2` and `models` should not be labeled `@example/quality` (trajectory H18).

## Execution Checklist
1. Split the path into components and identify the filename.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
   - If true, assign to `@example/payments`.
3. Check if the path starts with `sdk/tests/` (condition b).
   - If true, assign to `@example/quality` (unless overridden by other conditions).
4. Check for presence of `generated`, `v2`, or `models` in the path (conditions c, d, e).
   - If true, consider `@example/sdk-tooling` or `@example/core` based on filename extension.
5. Check if the filename ends with `.py` (condition f).
   - If true and condition b is also true, assign to `@example/sdk-tooling`.

## Cautions
- Filenames ending in `.ts` may not trigger `.py`-specific conditions.
- Multiple directory patterns (`v2/models`) may require prioritization based on path hierarchy.
- Default to `@example/core` only if no conditions apply, but verify against historical feedback.

Current observations and environment feedback always override this skill.