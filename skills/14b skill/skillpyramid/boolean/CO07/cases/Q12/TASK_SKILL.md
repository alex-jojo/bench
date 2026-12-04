# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path in a monorepo by evaluating conditions in a strict order: payments module priority, then test-specific directories, then generated/models + .py files, with a fallback to quality.

## Possible Strategies
1. **Check for Payments Module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Evaluate Test-Specific Directories**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core` or `@example/sdk-tooling` based on context.
3. **Check for Generated/Models + .py**: If the path contains `generated`, `v2`, or `models` **and** ends with `.py`, assign to `@example/core`.
4. **Default Fallback**: If none of the above apply, assign to `@example/quality` (for test files) or `@example/core` (for unclassified files).

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides a structured hierarchy for evaluating conditions. Payments module takes precedence, followed by test-specific directories, then generated/models + .py files.
- **CO-co07-h12**: Confirms that files in `sdk/tests/` with `.py` extensions map to `@example/core`, even if they contain `v2` or `custom` directories.
- **CO-co07-h18**: Clarifies that `generated` directories with `.py` files map to `@example/core`, overriding other conditions.
- **CO-co07-h17**: Emphasizes that paths starting with `sdk/tests/payments/` map to `@example/payments`, overriding other conditions like `v2` or `.py`.

## Execution Checklist
1. **Split the path**: `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` → components: `['sdk', 'tests', 'orders', 'v2', 'custom', 'codecs', 'test_dispatch_codec.py']`
2. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - `sdk/tests/orders/...` → No (not `payments`).
3. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes → Proceed to evaluate if it contains `generated`, `v2`, or `models` (conditions c/d/e).
4. **Check condition c/d/e + f**: Does the path contain `generated`, `v2`, or `models` **and** end with `.py`?  
   - Contains `v2` (condition d) and ends with `.py` (condition f) → Yes.
5. **Assign team**: Based on the above, the path satisfies condition c/d/e + f → Assign to `@example/core`.

## Cautions
- **Condition Order is Critical**: Payments module (condition a) must be evaluated first and takes precedence over other conditions.
- **Test-Specific Directories**: Paths starting with `sdk/tests/` may map to `@example/core` if they contain `v2`, `generated`, or `models` and end with `.py`.
- **Generated/Models + .py**: These combinations override other conditions and map to `@example/core`.
- **Default Fallback**: Only use `@example/quality` if no conditions are met and the file is a test file without `.py` or other markers.

Current observations and environment feedback always override this skill.