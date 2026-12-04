# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
Evaluate path components against prioritized conditions (a, b, c/d/e) to determine ownership, defaulting to core if no conditions match.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritized hierarchical evaluation of directory patterns ensures that earlier conditions (like `sdk/tests/`) override later ones (like `.py` files).
- **path-to-team-mapping-evaluation**: Standard evaluation of directory patterns for team assignment confirms that `generated`, `v2`, or `models` at any depth map to `@example/sdk-tooling`.
- **CO-co02-h08**: Dispatch.py files in `generated/models` directories map to `@example/sdk-tooling`, not `@example/payments`.

## Execution Checklist
1. **Check for `sdk/tests/` prefix**: If true, assign `@example/quality` immediately.
2. **Check if directory after `sdk/src/` is `payments`**: If true, assign `@example/payments`.
3. **Check for `generated`, `v2`, or `models` at any depth**: If true, assign `@example/sdk-tooling`.
4. **Check if filename ends with `.py`**: If no prior conditions matched, assign `@example/core`.
5. **Default fallback**: If none of the above apply, assign `@example/core`.

## Cautions
- Must strictly follow condition evaluation order: earlier conditions override later ones.
- `sdk/tests/` paths always map to `@example/quality`, regardless of other components.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.
- All directory pattern checks (`generated`, `v2`, `models`) apply at any depth in the path.

Current observations and environment feedback always override this skill.