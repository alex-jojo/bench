# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## Possible Strategies
Evaluate the file path against the following conditions in order:
1. Check if the path starts with `sdk/tests/` (condition b) → assign `@example/quality`
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → assign `@example/payments`
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) → assign `@example/sdk-tooling`
4. Check if the filename ends with `.py` (condition f) → assign `@example/core`

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritizes directory structure evaluation, ensuring earlier conditions override later ones.
- **path-to-team-mapping-evaluation**: Confirms the need for strict evaluation order, with `sdk/tests/` paths always mapping to `@example/quality`.
- **CO-co02-h10**: Highlights that `sdk/tests/` paths take precedence over other conditions like `models` or `.py` files.
- **CO-co02-h08**: Validates that `sdk/tests/` paths map to `@example/quality`, and confirms the order of conditions.
- **CO-co02-h13**: Emphasizes that `payments` as the immediate subdirectory of `sdk/src/` maps directly to `@example/payments`.

## Execution Checklist
1. **Split the path** into components: `sdk/src/payments/v1/custom/models/refund.py` → `["sdk", "src", "payments", "v1", "custom", "models", "refund.py"]`.
2. **Check condition b**: Does the path start with `sdk/tests/`? No → proceed.
3. **Check condition a**: Is the directory immediately after `sdk/src/` exactly `payments`? Yes → assign `@example/payments` immediately.
4. **No need to check further conditions** (c/d/e/f) since condition a is satisfied first.

## Cautions
- **Evaluation order is critical**: Earlier conditions (a, b) override later ones (c/d/e/f).
- **`payments` must be immediately after `sdk/src/`**: If `payments` appears deeper in the path (e.g., `sdk/src/other/payments/...`), it does not satisfy condition a.
- **`generated`, `v2`, or `models` at any depth** are only evaluated if no earlier conditions apply.
- **`.py` files only apply if no other conditions match**.

Current observations and environment feedback always override this skill.