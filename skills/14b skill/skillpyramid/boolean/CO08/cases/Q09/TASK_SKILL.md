# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign files to teams based on a layered decision tree of path conditions, where higher-priority rules override lower ones.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing conditions in sequence with explicit fallback to default.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides framework for condition-based team assignment.
- **CO-co08-h11**: Demonstrates handling of test files with codec-related paths.
- **CO-co08-h13**: Shows analysis of custom/test directories with v2 components.
- **CO-co08-h16**: Prioritizes `models` in the path for `@example/sdk-tooling`.

## Execution Checklist
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/` (highest priority):
   - If true, assign to `@example/payments`.

2. **If not**, check if path starts with `sdk/tests/`:
   - If true, evaluate nested conditions:
     - If path contains `generated`, `models`, or `v2` directories:
       - If file ends with `.py` → `@example/sdk-tooling`.
       - Else → `@example/quality` or `@example/core` (depending on context).
     - If no such directories, default to `@example/core`.

3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:
   - If file ends with `.py` → `@example/sdk-tooling`.
   - Else → `@example/core` or `@example/quality` (depending on context).

4. **Default to `@example/core`** for unclassified cases.

## Cautions
- Must strictly follow condition evaluation order.
- Default team is only used when all conditions fail.
- Filenames ending in `.ts` are not explicitly handled by conditions but may influence team assignment indirectly.
- Avoid assuming `.py` files always go to `@example/sdk-tooling` unless in `generated`/`models` contexts.
- `sdk/tests/` paths with `payments` override other conditions.

Current observations and environment feedback always override this skill.