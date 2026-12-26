# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path in a codebase using a strict hierarchical evaluation of path components, prioritizing specific directory patterns and fallback logic.

## Possible Strategies
Evaluate the file path against a strict order of conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for any directory component containing `generated`, `v2`, or `models` at any depth (conditions c/d/e).
4. If not, check if the filename ends with `.py` (condition f).
5. If none apply, use the default team assignment.

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides the foundation for hierarchical condition evaluation, ensuring strict precedence of conditions a → b → c/d/e → f.
- **path-based-team-assignment-logic**: Confirms that paths starting with `sdk/tests/` map to `@example/quality` as per CO-co01-h06.
- **CO-co01-h11**: Highlights that paths containing both `v2` and `models` directories at any depth map to `@example/core`, but this is evaluated only after conditions a and b are false.
- **CO-co01-h10**: Clarifies that conditions like `e AND f` (models and `.py`) map to `@example/sdk-tooling`, but these are evaluated only after conditions a, b, and c/d/e are false.

## Execution Checklist
1. **Parse the path**: Split the path on `/` and identify the filename.
2. **Check condition a**: Determine if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
   - If true, assign to `@example/payments`.
3. **Check condition b**: If condition a is false, check if the path starts with `sdk/tests/`.
   - If true, assign to `@example/quality`.
4. **Check conditions c/d/e**: If condition b is false, check for any directory component containing `generated`, `v2`, or `models` at any depth.
   - If `v2` and `models` are both present, assign to `@example/core`.
   - If only `generated` is present, assign to `@example/quality`.
5. **Check condition f**: If none of the above apply, check if the filename ends with `.py`.
   - If true, assign to `@example/sdk-tooling`.
6. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in the specified order (a → b → c/d/e → f) to ensure correct team assignment.
- **Avoid Assumptions**: Do not assume team ownership based on filename content alone unless explicitly required by a condition.
- **Nested Directories**: Conditions c/d/e can match directories at any depth, so ensure all components are checked.
- **Unresolved Alternatives**: The exact order of conditions like `v2` and `models` vs. `generated` may require further clarification if not explicitly tested.

Current observations and environment feedback always override this skill.