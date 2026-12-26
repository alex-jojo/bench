# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
Evaluate the file path using the following prioritized conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritizes direct module ownership patterns (e.g., `payments` directories under `sdk/src/` or `sdk/tests/`).
- **path-to-team-mapping-evaluation**: Uses directory depth analysis for `generated`, `v2`, and `models` patterns.
- **CO-co02-h08**: Confirms `sdk/tests/` paths map to `@example/quality` regardless of other components.
- **CO-co02-h02**: Confirms `sdk/src/payments/` or `sdk/tests/payments/` paths map to `@example/payments` regardless of deeper components like `v2` or `models`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes, assign `@example/payments` immediately.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes, assign `@example/quality` immediately.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If yes, assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Evaluation order is strictly enforced: earlier conditions override later ones.
- `sdk/tests/` paths always map to `@example/quality`, even if they contain `generated`, `v2`, or `models`.
- `payments` directories under `sdk/src/` or `sdk/tests/` take precedence over `generated`, `v2`, or `models` directories.
- `.py` files only determine the label if no other conditions apply (not relevant here, as the file is `.ts`).
- All directory pattern checks (`generated`, `v2`, `models`) apply at any depth in the path.

Current observations and environment feedback always override this skill.