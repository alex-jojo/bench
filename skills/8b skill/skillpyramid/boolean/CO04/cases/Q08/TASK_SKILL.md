# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on directory structure and filename, following priority rules.

## Possible Strategies
1. **Check for payments directory (condition a)**: If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, assign to `@example/payments`.
2. **Check for generated/v2/models directories (condition c/d/e)**: If any of these directories exist at any depth, assign to `@example/sdk-tooling`.
3. **Check for test files (condition b)**: If the path starts with `sdk/tests/` but does not meet condition a, assign to `@example/quality`.
4. **Default to core (condition f)**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **Condition a (payments directory)** takes precedence over other conditions. For example, `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies condition a and maps to `@example/payments` (CO-co04-h09).
- **Condition c/d/e (generated/v2/models)** can override condition a only if condition a is not met. For instance, `sdk/src/payments/v2/generated/models/refund.py` was incorrectly labeled as `@example/payments` due to condition a being evaluated first (CO-co04-h07).
- **Condition b (tests root)** is secondary to condition a. Paths like `sdk/tests/payments/...` are mapped to `@example/payments` regardless of other directories (CO-co04-h09).

## Execution Checklist
1. **Split the path** into components and identify the filename.
2. **Check condition a**: Does the path start with `sdk/tests/payments/` or `sdk/src/payments/`?
   - If **yes**, assign to `@example/payments`.
3. **If condition a is false**, check **condition c/d/e**: Does any directory component match `generated`, `v2`, or `models`?
   - If **yes**, assign to `@example/sdk-tooling`.
4. **If conditions a and c/d/e are false**, check **condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign to `@example/quality`.
5. **If all conditions are false**, assign to `@example/core` (condition f).

## Cautions
- **Condition a must be evaluated first** to avoid misclassification (e.g., `sdk/tests/payments/...` should not default to `@example/quality`).
- **Generated directories (condition c)** do not override condition a unless condition a is explicitly not satisfied.
- **Filename extensions (condition f)** are not used for team determination, as the task focuses on directory structure.

Current observations and environment feedback always override this skill.