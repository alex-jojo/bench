# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code-ownership-assignment based on hierarchical directory checks and explicit rules.

## Possible Strategies
1. Parse the file path into components.
2. Check for condition a: directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
3. Check for condition b: path starts with `sdk/tests/`.
4. Check for generated, v2, or models directories (condition c, d, e) or `.py` files (condition f).
5. Apply default (`@example/core`) if no conditions match.

## Retrieved Lessons
- **CO-co06-h12**: The presence of `v2` in the path may map to `@example/payments` in specific cases, though this contradicts standard rules.
- **CO-co06-h04**: Paths starting with `sdk/tests/` should be assigned to `@example/quality`, not `@example/core`.
- **CO-co06-h08**: Paths starting with `sdk/tests/` were incorrectly labeled `@example/core` in some cases, suggesting potential rule ambiguity.
- **CO-co06-h19**: Paths starting with `sdk/tests/` and containing `generated` were assigned to `@example/core`, indicating possible overrides for test files with specific subdirectories.
- **CO-co06-h02**: The presence of `generated`, `v2`, or `.py` files maps to `@example/sdk-tooling`.

## Execution Checklist
1. **Split the path** into components (e.g., `sdk/tests/orders/v2/custom/models/dispatch.test.ts` → `['sdk', 'tests', 'orders', 'v2', 'custom', 'models', 'dispatch.test.ts']`).
2. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If yes → assign `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → assign `@example/quality` **unless** another condition (c, d, e, or f) applies.
4. **Check condition c, d, e, or f**: Does the path contain `generated`, `v2`, `models` (at any depth), or end with `.py`?
   - If yes → assign `@example/sdk-tooling`.
5. **Default**: If none of the above apply → assign `@example/core`.

## Cautions
- **Condition b (sdk/tests/**) may conflict with condition c/d/e/f (generated, v2, models). In such cases, prioritize condition b unless explicitly overridden by rule exceptions.
- **Ambiguity in test file assignments**: Some test files (e.g., with `generated`) may map to `@example/core`, but this is not universally defined.
- **Rule conflicts**: CO-co06-h12 and CO-co06-h02 suggest that `v2` may map to `@example/payments` or `@example/sdk-tooling`, depending on context. Validate with additional examples.
- **Default fallback**: Only use `@example/core` when no conditions are met, as it is the least specific team.

Current observations and environment feedback always override this skill.