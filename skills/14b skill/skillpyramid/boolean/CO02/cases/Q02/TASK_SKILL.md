# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## Possible Strategies
Evaluate file paths against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing directory structure over filename extensions.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritizes directory structure over filename. For paths starting with `sdk/tests/`, assign `@example/quality` immediately.
- **CO-co02-h10**: Confirms that paths starting with `sdk/tests/` are assigned `@example/quality`, overriding other conditions like `models` or `.py`.
- **CO-co02-h08**: Associates paths with `sdk/tests/` to `@example/quality` even if they contain `generated`, `v2`, or `models` directories.

## Execution Checklist
1. **Check for condition b**: If the path starts with `sdk/tests/`, assign `@example/quality` immediately.
2. **Check for condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`.
4. **Check for condition f**: If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**: If none of the above apply, assign `@example/core`.

## Cautions
- Evaluation order is critical: earlier conditions override later ones.
- Paths starting with `sdk/tests/` always map to `@example/quality`, regardless of other components.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.

Current observations and environment feedback always override this skill.