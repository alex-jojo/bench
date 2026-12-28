# Determine Team for Test Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on path structure using priority-based conditions.

## Possible Strategies
1. Check if the path meets condition a (sdk/src/payments/ or sdk/tests/payments/).
2. If not, check condition b (path starts with sdk/tests/).
3. If not, check condition c (directory contains generated).
4. If not, check condition d (directory contains v2).
5. If not, check condition e (directory contains models).
6. If not, check condition f (filename ends with .py).
7. If none are met, default to @example/core.

## Retrieved Lessons
- CO-co11-h19: Evaluates conditions in order (a → b → c → d → e → f) with explicit team mappings.
- CO-co11-h16: Uses path-based logic for test files with deterministic condition checks.
- CO-co11-h11: Delegates to a standardized path evaluation skill with ordered condition checks.

## Execution Checklist
- Split the path into components.
- Check if the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, return `@example/payments`.
- Else, check if the path starts with `sdk/tests/` (condition b). If true, return `@example/payments`.
- Else, check if any directory component is `generated` (condition c). If true, return `@example/sdk-tooling`.
- Else, check if any directory component is `v2` (condition d). If true, return `@example/core`.
- Else, check if any directory component is `models` (condition e). If true, return `@example/core`.
- Else, check if the filename ends with `.py` (condition f). If true, return `@example/core`.
- Else, return default `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Avoid assuming directory structures not explicitly defined in the path.
- Current observations and environment feedback always override this skill.