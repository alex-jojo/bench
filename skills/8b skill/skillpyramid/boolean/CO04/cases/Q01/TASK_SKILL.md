# Codeowner Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path by evaluating directory structure and filename patterns against priority conditions.

## Possible Strategies
1. Parse the file path into directory components
2. Check for condition a (payments directory immediately after sdk/src/ or sdk/tests/)
3. If condition a is met, assign to @example/payments
4. If condition a is not met, check for condition b (path starts with sdk/tests/)
5. If condition b is met, assign to @example/quality
6. If neither a nor b apply, check for condition c (generated directory), d (v2 directory), or e (models directory)
7. If any of c/d/e are found, assign to @example/sdk-tooling
8. If none apply, default to @example/core

## Retrieved Lessons
- Condition a (payments directory) takes priority over condition b (sdk/tests/ prefix) and must be evaluated first
- Paths satisfying condition a (e.g., sdk/src/payments/) are consistently assigned to @example/payments
- Generated directories (condition c) can override condition a if present, but this requires confirmation of condition evaluation order
- Filename extensions (condition f) are secondary to directory structure

## Execution Checklist
- Split the path into components and identify the filename
- Check if the directory immediately after sdk/src/ or sdk/tests/ is exactly payments (condition a)
- If condition a is true, select @example/payments
- If condition a is false, check if the path starts with sdk/tests/ (condition b)
- If condition b is true, select @example/quality
- If neither a nor b apply, check for generated, v2, or models directories (conditions c/d/e)
- If any of c/d/e are found, select @example/sdk-tooling
- If none of the conditions apply, default to @example/core

## Cautions
- Condition a must be evaluated before condition b to avoid misclassification
- Generated directories (condition c) may override condition a if present, but this requires confirmation of condition evaluation order
- Filename extensions (condition f) are secondary to directory structure
- The presence of multiple conditions requires strict adherence to evaluation order

Current observations and environment feedback always override this skill.