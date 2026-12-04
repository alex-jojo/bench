# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on structured condition checks.

## Possible Strategies
Evaluate conditions in sequence:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e) in that order, or if the filename ends with `.py` (condition f).
4. Default to `@example/core` if no conditions match.

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory check takes precedence for `@example/payments` assignment.
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth are assigned to `@example/sdk-tooling`, overriding earlier conditions if applicable.
- **ordered-path-evaluation**: Conditions are evaluated in strict sequence (a → b → c/d/e/f), with the first true condition determining the outcome.

## Execution Checklist
1. **Check condition a**: Split the path on `/`. If the component immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check conditions c/d/e/f**: 
   - If any directory component is `generated`, assign to `@example/sdk-tooling`.
   - If any directory component is `v2`, assign to `@example/sdk-tooling`.
   - If any directory component is `models`, assign to `@example/sdk-tooling`.
   - If the filename ends with `.py`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c → d → e → f).
- Do not assume team mappings not explicitly defined in the rules.
- Verify that directory checks account for any depth, not just immediate parents.
- The presence of `v2` or `models` in the path overrides earlier conditions if they are not met.

Current observations and environment feedback always override this skill.