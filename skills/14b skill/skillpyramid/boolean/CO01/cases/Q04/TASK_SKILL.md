# Ordered Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate three ordered conditions based on path components and filename:
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
2. **Condition b**: If the path starts with `sdk/tests/` **and** does **not** contain `generated`, `v2`, or `models` directories, assign to `@example/quality`.
3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` **and** the file is **not** a `.py` file, assign to `@example/sdk-tooling`.
4. **Default**: Assign to `@example/core` if none of the above apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Provides the hierarchical evaluation framework for conditions a, b, and c/d/e.
- **hierarchical-path-team-assignment**: Confirms that conditions must be evaluated in strict order, with earlier conditions overriding later ones.
- **CO-co01-h05**: Demonstrates that files in `sdk/tests/` with `models` directories **and** `.py` extensions fall into the **default** (`@example/core`) unless explicitly matched by earlier conditions.
- **CO-co01-h10**: Confirms that the default applies when none of the conditions are met, even if some facts (e.g., `generated`, `v2`) are present.

## Execution Checklist
1. **Check Condition a**:
   - Split the path on `/`. The directory immediately after `sdk/src/` or `sdk/tests/` must be exactly `payments`.
   - If true, assign `@example/payments`.

2. **Check Condition b**:
   - If the path starts with `sdk/tests/` **and** **does not** contain any directory component `generated`, `v2`, or `models` **at any depth**, assign `@example/quality`.

3. **Check Condition c/d/e**:
   - If any directory component (at any depth) is `generated`, `v2`, or `models` **and** the filename **does not** end with `.py`, assign `@example/sdk-tooling`.

4. **Default**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- **Strict Order**: Conditions are evaluated in sequence; earlier conditions override later ones. Do not skip conditions based on assumptions.
- **Depth-Insensitive Checks**: Directories like `generated`, `v2`, or `models` are checked at any depth in the path.
- **File Extension Priority**: Condition c/d/e **requires** the file **not** to end with `.py`. If the file **does** end with `.py`, it falls into the **default** unless condition a applies.
- **Test Path Handling**: Files in `sdk/tests/` with `generated`, `v2`, or `models` directories and `.py` extensions (like the example in CO-co01-h05) **must** default to `@example/core` unless explicitly matched by earlier conditions.

Current observations and environment feedback always override this skill.