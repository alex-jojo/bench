# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
1. **Payments Module Check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` immediately.
2. **Test File Evaluation**: If the path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`. Otherwise, assign `@example/quality`.
3. **Generated/Model Files Check**: If any directory contains `generated`, `v2`, or `models` and the file ends with `.py`, assign `@example/sdk-tooling`.
4. **Default Assignment**: If none of the above conditions are met, assign `@example/core`.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize conditions in order and use the first matching rule.
- **ordered-path-team-assignment**: Evaluate path components against prioritized conditions.
- **CO-co03-h05**: When a file path starts with `sdk/tests/` and contains `models` (regardless of depth), assign to `@example/sdk-tooling` even if the filename is not `.py`.
- **CO-co03-h11**: Presence of `generated`, `v2`, or `models` in the path (at any depth) under `sdk/tests/` directly maps to `@example/sdk-tooling`.

## Execution Checklist
1. **Check for Payments Module**: 
   - Split the path into components. 
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.

2. **Check for Test Files with Generated/v2/Models**:
   - If the path starts with `sdk/tests/`, look for any occurrence of `generated`, `v2`, or `models` in the directory components (at any depth).
   - If found, assign `@example/sdk-tooling`.

3. **Check for Generated/v2/Models with .py Files**:
   - If the path contains `generated`, `v2`, or `models` (at any depth) and the filename ends with `.py`, assign `@example/sdk-tooling`.

4. **Default to Core**:
   - If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in the correct order: **a > b > c/d/e/f**.
- Verify that directory checks apply at any depth, not just the immediate parent.
- Confirm filename extensions match condition f requirements (`.py`).
- **Note**: The presence of `models`, `v2`, or `generated` in `sdk/tests/` paths overrides the need for `.py` files for `@example/sdk-tooling` assignment, as per retrieved skills.

Current observations and environment feedback always override this skill.