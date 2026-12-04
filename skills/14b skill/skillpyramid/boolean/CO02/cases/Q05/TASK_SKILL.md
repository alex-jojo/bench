# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
1. **Check for condition a** (payments directory immediately after `sdk/src/` or `sdk/tests/`)
2. **If not, check for condition b** (path starts with `sdk/tests/`)
3. **If not, check for generated, v2, or models directories** at any depth
4. **Default to @example/core** if none apply

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritized evaluation of directory patterns for team ownership. Earlier conditions override later ones.
- **path-to-team-mapping-evaluation**: Hierarchical evaluation of file paths for team determination. `sdk/tests/` paths always map to `@example/quality` unless overridden by `payments` directory.
- **CO-co02-h08**: Paths starting with `sdk/tests/` are assigned to `@example/quality`, but `payments` directories under `sdk/tests/` override this and map to `@example/payments`.

## Execution Checklist
1. **Check condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **If condition a is false**, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. **If neither a nor b applies**, check if any directory component is `generated`, `v2`, or `models` (at any depth). If true, assign `@example/sdk-tooling`.
4. **If none of the above apply**, assign `@example/core` as the default.

## Cautions
- **Strict evaluation order**: Condition a must be checked before condition b. `payments` directories under `sdk/tests/` override `sdk/tests/` paths.
- **Generated/v2/models directories**: These only apply if conditions a and b are false.
- **Filename extensions**: `.py` files only determine the label if no other conditions apply. In this task, the file extension (`.ts`) is irrelevant here.
- **Path depth**: For conditions c, d, and e, matching directories can occur at any depth (e.g., `generated/models/file.ts` satisfies both c and e).

Current observations and environment feedback always override this skill.