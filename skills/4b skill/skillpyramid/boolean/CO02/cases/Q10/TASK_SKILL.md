# CODEOWNERS PATH ANALYSIS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a file path into one of the allowed teams based on directory structure and condition hierarchy.

## Possible Strategies
1. Split the path into components starting from `sdk/src/` or `sdk/tests/`.
2. Check if the immediate directory after `sdk/src/` is `payments` (condition a).
3. If not, check if the path starts with `sdk/tests/` (condition b).
4. If neither a nor b apply, check for `generated` (c), `v2` (d), or `models` (e) directories at any depth.
5. Finally, check if the filename ends with `.py` (condition f).
6. Apply the default team if no conditions are met.

## Retrieved Lessons
- **CO-co02-h09**: Paths starting with `sdk/src/payments/` directly map to `@example/payments`, overriding other conditions like `generated` or `v2`.
- **CO-co02-h04**: `generated` directories map to `@example/sdk-tooling` if no higher-priority conditions (a/b) are met.
- **CO-co02-h18**: `sdk/tests/` paths map to `@example/quality`, prioritizing over `payments` directories.

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the directory immediately after `sdk/src/` is `payments`:
   - If yes, assign `@example/payments`.
   - If no, proceed to next condition.
3. Check if the path starts with `sdk/tests/`:
   - If yes, assign `@example/quality`.
   - If no, proceed to next condition.
4. Check if any directory component is `generated`, `v2`, or `models`:
   - If `generated` is present, assign `@example/sdk-tooling`.
   - If `v2` or `models` are present, assign `@example/core`.
   - If multiple conditions apply, prioritize the first valid one in the ordered sequence.
5. Check if the filename ends with `.py`:
   - If yes, this is only relevant if no higher-priority conditions (a/b/c/d/e) are met.
6. If none of the conditions apply, assign the default team (`@example/core`).

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → f.
- File extensions (e.g., `.py`) only matter if no higher-priority conditions (a/b/c/d/e) are met.
- The presence of `generated`, `v2`, or `models` does not override condition a unless a is invalid (e.g., `sdk/tests/payments/`).
- Always prioritize `sdk/src/payments/` over `sdk/tests/payments/` for team assignment.
Current observations and environment feedback always override this skill.