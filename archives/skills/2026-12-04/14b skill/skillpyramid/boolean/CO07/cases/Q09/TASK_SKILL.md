# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
1. Check for payments module priority (condition a)
2. Evaluate test-specific directories (condition b)
3. Check for generated/models + .py (conditions c/d/e + f)
4. Default fallback to core or quality

## Retrieved Lessons
- From `hierarchical-path-team-assignment`: Condition a (payments module) takes precedence over other conditions when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- From `CO-co07-h17`: Even with `v2` or test file extensions, condition a overrides other conditions
- From `CO-co07-h04`: When condition a is met, it overrides `models` + `.py` combinations
- From `CO-co07-h18`: Generated directories with `.py` files map to `@example/core` but only when condition a is not met

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - Yes → Assign `@example/payments`
   - No → Proceed to next condition

2. **Check condition b**: Does the path start with `sdk/tests/`?
   - Yes → Check if any of c/d/e are true
     - If c/d/e are true → Assign `@example/core`
     - If not → Assign `@example/quality`
   - No → Proceed to next condition

3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - Yes → Check if filename ends with `.py` (condition f)
     - Yes → Assign `@example/core`
     - No → Assign `@example/sdk-tooling`
   - No → Proceed to default

4. **Default assignment**:
   - If none of the above apply → Assign `@example/core` for unclassified files or `@example/quality` for test files

## Cautions
- Always evaluate conditions in strict order: a → b → c/d/e → default
- Condition a (payments module) takes precedence over all other conditions
- The presence of `generated`, `v2`, or `models` only matters when condition a is false
- `.py` files in non-test contexts may still map to `@example/payments` if condition a is met

Current observations and environment feedback always override this skill.