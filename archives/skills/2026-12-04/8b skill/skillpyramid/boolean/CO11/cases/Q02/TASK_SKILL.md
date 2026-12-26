# Codeowners Team Detection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on the repository's CODEOWNERS policy conditions.

## Possible Strategies
1. Check if the path matches condition a (payments directory after sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests)
3. If not, check for presence of generated/v2/models directories (conditions c/d/e)
4. If none match, use the default team

## Retrieved Lessons
- Paths under `sdk/tests/payments/` (condition a) always map to `@example/payments` regardless of subdirectories or filenames
- Paths starting with `sdk/tests/` (condition b) map to `@example/quality` unless overridden by condition a
- Directories named `v2` (condition d) or `models` (condition e) map to `@example/sdk-tooling` or `@example/core` respectively
- Files ending with `.py` (condition f) do not directly affect team ownership but may influence condition evaluation order

## Execution Checklist
1. Split the path on `/` and identify directory components
2. Check if the path matches condition a: 
   - Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
3. If condition a is true, assign `@example/payments`
4. If condition a is false, check condition b: 
   - Does the path start with `sdk/tests/`?
5. If condition b is true, assign `@example/quality`
6. If conditions a/b are false, check for:
   - Any directory named `generated` (condition c)
   - Any directory named `v2` (condition d)
   - Any directory named `models` (condition e)
7. If any of c/d/e are true, assign corresponding team (`@example/sdk-tooling` for v2, `@example/core` for models)
8. If none of the conditions are met, use the default team `@example/sdk-tooling`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Ensure directory components are checked at any depth for c/d/e
- Avoid assuming file extensions (.ts/.py) affect ownership
- The presence of `v2` or `models` directories may override other conditions if they appear earlier in the path

Current observations and environment feedback always override this skill.