# Path Ownership Evaluation for SDK Files

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four teams (`@example/payments`, `@example/core`, `@example/sdk-tooling`, `@example/quality`) based on hierarchical path conditions.

## Possible Strategies
Evaluate path components in strict priority order: **a (payments module) > b (test directory) > c/d/e (generated/v2/models) > f (filename ends with .py)**. Use the first matching condition to assign ownership.

## Retrieved Lessons
- **CO-co06-h01**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` **always** map to `@example/payments`, even if deeper directories like `v2` or `generated` exist.
- **hierarchical-path-evaluation**: Condition **a** takes precedence over all others. Only evaluate **c/d/e** or **f** if **a** is false.
- **CO-co06-h14**: While `v2`/`models` may suggest `@example/quality` in some contexts, they **do not override** condition **a** if it is true.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **yes**, assign `@example/payments` immediately.
   - If **no**, proceed to condition **b**.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign `@example/core`.
   - If **no**, proceed to condition **c/d/e**.
3. **Check for `generated`/`v2`/`models`** (any depth):
   - If all three (`generated`, `v2`, `models`) are present, assign `@example/core`.
   - If only one or two are present, assign `@example/sdk-tooling`.
4. **Check condition f**: Does the filename end with `.py`?
   - If **yes**, assign `@example/sdk-tooling`.
   - If **no**, default to `@example/core`.

## Cautions
- **Never** skip condition **a** unless it is explicitly false. The presence of `v2`/`models` in deeper directories does not override **a**.
- Avoid conflating directory depth with condition priority (e.g., `models` at any depth still satisfies **e**).
- Ensure `.py` files are only considered after all higher-priority conditions (a, b, c/d/e) are evaluated.

Current observations and environment feedback always override this skill.