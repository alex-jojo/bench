# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate path conditions in strict order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. Check if the path starts with `sdk/tests/` (but not under `payments`).
3. Check if any directory component is `generated`, `v2`, or `models`.
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Provides the core logic for evaluating path conditions in strict order.
- **hierarchical-path-team-assignment**: Reinforces the importance of ordered condition evaluation.
- **CO-co01-h02**: Highlights the relevance of generated, models, and v2 directories.
- **CO-co01-h06**: Emphasizes the importance of payments directory in ownership determination.

## Execution Checklist
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.
3. **Check Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Must strictly follow condition evaluation order; later conditions should not override earlier matches.
- Must handle all six facts exactly once across conditions.
- If a path contains `generated`, `v2`, or `models`, ensure they are checked only after conditions a and b are evaluated.
- File extensions (e.g., `.py`) are not explicitly evaluated unless part of condition a.

Current observations and environment feedback always override this skill.