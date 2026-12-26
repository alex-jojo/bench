# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on its path in the repository using a strict hierarchical evaluation of directory components.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if the immediate directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Condition a takes precedence over all other conditions, even if deeper directories contain `v2` or `models`.
- **CO-co01-h06**: Paths under `sdk/tests/payments/` are explicitly assigned to `@example/payments`, overriding other conditions.
- **CO-co01-h18**: Confirmed that `sdk/tests/payments/...` paths map to `@example/payments` regardless of deeper components.

## Execution Checklist
1. Split the path into components: `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` → `["sdk", "tests", "payments", "v1", "custom", "codecs", "refund_codec.test.ts"]`.
2. **Check condition a**: The directory immediately after `sdk/tests/` is `payments` → ✅ Condition a is satisfied.
3. Assign `@example/payments` based on condition a, overriding other conditions.

## Cautions
- Strictly follow condition evaluation order: a → b → c/d/e → default.
- Do not assume filename extensions (e.g., `.test.ts`) affect team assignment unless explicitly required by conditions.
- Ensure `generated`, `v2`, or `models` checks are depth-agnostic (apply to any directory level).

Current observations and environment feedback always override this skill.