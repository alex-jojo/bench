# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating conditions in order and applying the first matching rule from the CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition **b**). If true, assign to `@example/quality`.
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**). If true, assign to `@example/payments`.
3. If not, check if the filename ends with `.py` (condition **f**). If true, assign to `@example/core`.
4. If none match, use the default team `@example/sdk-tooling`.

## Retrieved Lessons
- Paths starting with `sdk/tests/` (condition **b**) are always assigned to `@example/quality`, overriding other potential conditions like `v2` (condition **d**).
- The presence of `generated`, `v2`, or `models` directories (conditions **c**, **d**, **e**) does not override condition **b** when it is met.
- If no conditions are met, the default team is `@example/sdk-tooling`.

## Execution Checklist
- Check if the path starts with `sdk/tests/`. If yes, select `@example/quality`.
- If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. If yes, select `@example/payments`.
- If not, check if the filename ends with `.py`. If yes, select `@example/core`.
- If none of the above, select the default team `@example/sdk-tooling`.

## Cautions
- Condition **b** (sdk/tests/) consistently maps to `@example/quality` despite conflicting examples.
- The default team `@example/sdk-tooling` is only used when no conditions are met.
- Condition **a** (payments directory) takes precedence over condition **f** (filename .py) when both are true.

Current observations and environment feedback always override this skill.