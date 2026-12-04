# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path using a strict priority hierarchy, evaluating conditions a, b, and (c/d/e) in order.

## Possible Strategies
Apply the priority-based logic from retrieved skills:
1. Check if the path starts with `sdk/src/payments` or `sdk/tests/payments` (Condition a) → assign to @example/payments.
2. If not, check if the path starts with `sdk/tests/` (Condition b) → if true, check for presence of `generated`, `v2`, or `models` (conditions c/d/e) **and** if the filename ends with `.py` (condition f) → assign to @example/sdk-tooling.
3. If not, check for presence of `generated`, `v2`, or `models` at any depth (conditions c/d/e) → assign to @example/core.
4. Default to @example/quality if none of the above apply.

## Retrieved Lessons
- **CO-co11-h19**: Default to @example/quality for non-payments paths under `sdk/src/`.
- **CO-co11-h08**: Delegation logic for payments-related paths ensures `@example/payments` is assigned when condition a is met.
- **CO-co11-h11**: Hierarchical mapping for SDK files with `orders`/`models` components confirms that paths with `models` and `.py` extensions are evaluated based on condition b and c/d/e.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments` or `sdk/tests/payments`?  
   - If yes → assign `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - If yes → check if any of `generated`, `v2`, or `models` are present **and** filename ends with `.py`.  
     - If both true → assign `@example/sdk-tooling`.
3. **Check Conditions c/d/e**: Are any of `generated`, `v2`, or `models` present at any depth?  
   - If yes → assign `@example/core`.
4. **Default**: If none of the above → assign `@example/quality`.

## Cautions
- Strictly follow the priority order: a > b > c/d/e > default.
- Avoid assuming `.py` files in `sdk/src/` paths map to `@example/sdk-tooling` unless condition b is true.
- `@example/core` is reserved for paths with `generated`, `v2`, or `models` **without** `sdk/tests/` prefix.
- `@example/quality` is a fallback and may require further investigation.

Current observations and environment feedback always override this skill.