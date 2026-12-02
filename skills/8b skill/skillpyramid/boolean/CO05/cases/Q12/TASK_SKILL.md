# Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns, prioritizing SDK tooling for paths with generated/v2/models components, payments directories, or tests.

## Possible Strategies
1. **Check for generated/v2/models**: If any directory component is exactly `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`.
2. **Check for payments directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
3. **Check for tests directory**: If the path starts with `sdk/tests/`, assign `@example/quality`.
4. **Default**: If none of the above conditions apply, assign `@example/core` (filename ends with `.py`).

## Retrieved Lessons
- **Generated/v2/models directories** (conditions c/d/e) map to `@example/sdk-tooling` (from CO-co05-h18, CO-co05-h15, and sdk-tooling-payments).
- **Payments directory** (condition a) maps to `@example/payments` (from CO-co05-h04, CO-co05-h02).
- **Tests directory** (condition b) maps to `@example/quality` (from CO-co05-h13, CO-co05-h15).
- **Default** (no conditions met) maps to `@example/core` (from CO-co05-h02, CO-co05-h04).

## Execution Checklist
- **Check for generated/v2/models**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - If yes → `@example/sdk-tooling`  
  - If no → Proceed to next condition.
- **Check for payments directory**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes → `@example/payments`  
  - If no → Proceed to next condition.
- **Check for tests directory**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality`  
  - If no → Default to `@example/core`.

## Cautions
- **Order matters**: Generated/v2/models directories override payments and tests directories.
- **Nested directories**: `generated` or `models` in subdirectories still trigger SDK tooling.
- **Filename endings**: `.py` files default to `@example/core` unless overridden by directory conditions.
- **Ambiguity**: Conflicting conditions (e.g., `sdk/tests/payments/`) are resolved by prioritizing payments directory over tests.

Current observations and environment feedback always override this skill.