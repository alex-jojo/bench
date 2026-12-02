# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and c/d/e) to determine team ownership, defaulting to core if no condition matches.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Hierarchical evaluation of path components for ownership.
- **hierarchical-path-team-assignment**: Ordered condition checking for team assignment.
- **CO-co01-h06**: Dispatch_codec.py patterns in path evaluation.

## Execution Checklist
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.
3. **Check Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Ensure strict order of condition evaluation.
- Verify that directory checks are depth-agnostic for `generated`, `v2`, or `models`.
- Confirm filename extension checks are case-sensitive.

Current observations and environment feedback always override this skill.