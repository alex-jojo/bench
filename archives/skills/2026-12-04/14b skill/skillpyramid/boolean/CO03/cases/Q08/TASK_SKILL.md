# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the CODEOWNERS policy's ordered path evaluation rules.

## Possible Strategies
Evaluate the file path against the following conditions in sequence:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for any directory component containing `generated`, `v2`, or `models` (conditions c, d, e) in order.
4. If none apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory evaluation takes precedence unless overridden by deeper conditions.
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth are assigned to `@example/sdk-tooling` even if they match earlier conditions.
- **ordered-path-evaluation**: Enforces strict evaluation order (a → b → c/d/e/f) and defines team assignments based on the first true condition.

## Execution Checklist
1. **Split the path** on `/` and identify the directory components.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **If condition a is false**, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
4. **If condition b is false**, check for any directory component containing `generated`, `v2`, or `models` in that specific order:
   - If `generated` is found, assign to `@example/sdk-tooling`.
   - If `v2` is found, assign to `@example/sdk-tooling`.
   - If `models` is found, assign to `@example/sdk-tooling`.
5. **If none of the above conditions apply**, default to `@example/core`.

## Cautions
- Override rules for `generated`, `v2`, or `models` directories may require re-evaluation of condition priority if they appear after condition a.
- Ensure that filename extension checks (e.g., `.py` in condition f) are only applied when relevant to the task.
- Verify that later directory components named `payments` are explicitly ignored per rule a.

Current observations and environment feedback always override this skill.