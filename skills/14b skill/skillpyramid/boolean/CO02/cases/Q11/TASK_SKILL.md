# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
Evaluate path components in the following prioritized order:
1. Check if the path starts with `sdk/tests/` (condition b) → assign `@example/quality` immediately.
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → assign `@example/payments`.
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, e) → assign `@example/sdk-tooling`.
4. If none of the above, check if the filename ends with `.py` (condition f) → assign `@example/core`.
5. Default to `@example/core` if none apply.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritizes directory patterns for team assignment, with `sdk/tests/` paths always mapping to `@example/quality`.
- **path-to-team-mapping-evaluation**: Confirms that `sdk/tests/` paths override other conditions, and `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models`.
- **CO-co02-h10**: Emphasizes that `sdk/tests/` paths are always assigned to `@example/quality`, regardless of other components like `models` or `.py` files.

## Execution Checklist
1. **Check for `sdk/tests/` prefix**: If true, assign `@example/quality` immediately.
2. **Check for `payments` directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for `generated`, `v2`, or `models` directories**: If any of these exist at any depth in the path, assign `@example/sdk-tooling`.
4. **Check for `.py` filename**: If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**: Assign `@example/core` if none of the above apply.

## Cautions
- The presence of `sdk/tests/` in the path always maps to `@example/quality`, overriding other conditions.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.
- All directory pattern checks (e.g., `generated`, `v2`, `models`) apply at any depth in the path.
- File extensions like `.ts` are not explicitly defined in the rules and may not influence the outcome.

Current observations and environment feedback always override this skill.