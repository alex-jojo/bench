# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions: 
1. Check if the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments` (highest priority).
2. Check for presence of `generated`, `v2`, or `models` directories (at any depth) **and** a `.py` file extension.
3. Check if the path starts with `sdk/tests/` (defaults to `@example/quality` unless overridden).

## Retrieved Lessons
- "path-to-team-assignment-rules" provides structure for evaluating path components against ownership rules, emphasizing strict condition evaluation order and explicit default handling.

## Execution Checklist
1. **Split the path** into components and identify the filename.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **If not**, check for presence of `generated`, `v2`, or `models` directories **and** a `.py` file extension. If true, assign to `@example/sdk-tooling`.
4. **If not**, check if the path starts with `sdk/tests/`. If true, assign to `@example/quality`.
5. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Strictly follow condition evaluation order: `@example/payments` takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- The presence of `payments` as the immediate subdirectory under `sdk/src/` or `sdk/tests/` must be confirmed before checking other conditions.

Current observations and environment feedback always override this skill.