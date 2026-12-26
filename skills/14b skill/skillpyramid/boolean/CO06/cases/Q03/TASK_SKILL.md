# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team label for a file path using a strict hierarchical evaluation of conditions.

## Possible Strategies
Evaluate path conditions in strict order: a (payments directory) → b (tests prefix) → c/d/e (generated/v2/models directories) → f (py files). Use the first matching condition to assign a team label.

## Retrieved Lessons
- **hierarchical-path-evaluation**: Provides the ordered condition evaluation framework, prioritizing `a > b > c/d/e > f`.
- **CO-co06-h01**: Confirms that `sdk/src/payments/` paths map to `@example/payments` regardless of deeper directories.
- **CO-co06-h09**: Demonstrates that `sdk/tests/payments/` paths map to `@example/payments` due to condition **a**.
- **CO-co06-h02**: Shows that presence of `generated`, `v2`, and `.py` maps to `@example/sdk-tooling`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/` but not satisfy **a**? If yes, assign `@example/core`.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth? 
   - If all three (`generated`, `v2`, `models`) are present, assign `@example/core`.
   - If only one or two are present, assign `@example/sdk-tooling`.
4. **Check condition f**: If none of the above apply and the file ends with `.py`, assign `@example/sdk-tooling`.
5. **Default**: If no conditions match, assign `@example/core`.

## Cautions
- Strictly follow the evaluation order: **a > b > c/d/e > f**. Do not override earlier conditions.
- `@example/payments` is only assigned if condition **a** is explicitly satisfied.
- Presence of `models` alone (without `generated` or `v2`) still maps to `@example/sdk-tooling`.
- `.ts` files (not `.py`) are not subject to condition **f**.

Current observations and environment feedback always override this skill.