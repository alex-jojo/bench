# Determine Team by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on the repository's CODEOWNERS policy, using a set of conditional checks on the file's directory structure and filename.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the path contains any of the directories `generated`, `v2`, or `models` (conditions c, d, e).
3. Check if the filename ends with `.py` (condition f).
4. Use the default team if none of the above conditions are met.

## Retrieved Lessons
- **Condition b** (`sdk/tests/`) maps to `@example/quality` when true.
- **Conditions c, d, e** (`generated`, `v2`, `models`) map to `@example/payments` when true.
- **Condition f** (`filename ends with .py`) maps to `@example/core` when true.
- **Condition a** (`payments` directory after `sdk/src/` or `sdk/tests/`) maps to `@example/payments` when true.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/`**:
   - If true, assign team `@example/quality`.
   - If false, proceed to next check.
2. **Check if the path contains any of the directories `generated`, `v2`, or `models`**:
   - If true, assign team `@example/payments`.
   - If false, proceed to next check.
3. **Check if the filename ends with `.py`**:
   - If true, assign team `@example/core`.
   - If false, use the default team.

## Cautions
- Conditions must be checked in order of priority: a, (c/d/e), b, f.
- Only the first matching condition determines the team.
- The default team is used if no conditions apply.
- The presence of multiple conditions (e.g., both `v2` and `models`) does not override the priority order.
- The filename ending with `.py` (condition f) is only relevant if none of the other conditions are met.

Current observations and environment feedback always override this skill.