# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
Evaluate the file path against prioritized conditions:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).
3. Check if the path starts with `sdk/tests/` (condition b).
4. Check if the filename ends with `.py` (condition f).
5. Default to `@example/core` if none apply.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritize conditions in strict order, with `payments` directories under `sdk/src/` or `sdk/tests/` taking precedence over `generated`, `v2`, or `models` directories.
- **CO-co02-h13**: Paths starting with `sdk/src/payments/` must map to `@example/payments`, regardless of deeper components.
- **CO-co02-h08**: Paths starting with `sdk/tests/` map to `@example/quality`, but this does not apply to `sdk/src/` paths.

## Execution Checklist
1. **Check for payments module**:
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately.
2. **Check for generated/tooling directories**:
   - If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.
3. **Check for test paths**:
   - If the path starts with `sdk/tests/`, assign `@example/quality`.
4. **Check for Python files**:
   - If the filename ends with `.py` and no prior conditions matched, assign `@example/core`.
5. **Default fallback**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- Evaluation order is strictly enforced: earlier conditions override later ones.
- `sdk/src/payments/` paths always map to `@example/payments`, even if they contain `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply.
- All directory pattern checks (e.g., `generated`, `v2`, `models`) apply at any depth in the path.

Current observations and environment feedback always override this skill.