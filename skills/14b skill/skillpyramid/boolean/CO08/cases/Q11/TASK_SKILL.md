# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign files to teams based on a layered decision tree of path conditions, where higher-priority rules override lower ones.

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e/f) to determine team ownership, defaulting to core if no conditions match.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides the core logic for evaluating path conditions in order of precedence.
- **CO-co08-h02**: Shows that files in `sdk/src/` with `models` (but not `payments` or `tests`) map to `@example/sdk-tooling`.
- **CO-co08-h11**: Indicates that `sdk/tests/` paths with `generated`/`models`/`.py` files map to `@example/payments` in some contexts.

## Execution Checklist
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/` (highest priority):
   - If true, assign to `@example/payments`.
2. **If not**, check if path starts with `sdk/tests/`:
   - If true, evaluate nested conditions:
     - Presence of `generated`, `models`, or `v2` directories + `.py` file → `@example/sdk-tooling`.
     - Otherwise → `@example/quality`.
3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:
   - If found and file ends with `.py` → `@example/sdk-tooling`.
   - Otherwise → `@example/core`.
4. **Default to `@example/core`** for unclassified cases.

## Cautions
- The condition ordering (a > b > c/d/e/f) is critical for correct evaluation.
- The default `@example/core` is only used when no other condition matches.
- Must strictly follow the path interpretation rules provided in the task definition.

Current observations and environment feedback always override this skill.