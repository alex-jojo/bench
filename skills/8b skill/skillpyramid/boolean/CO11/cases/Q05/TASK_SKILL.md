# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
2. If not, check if the path starts with sdk/tests/ (condition b)
3. If neither apply, check for directory components matching generated, v2, or models (conditions c/d/e)
4. If none of the above, use the default team

## Retrieved Lessons
- Conditions must be evaluated in strict order: a → b → c/d/e → default
- The presence of "v2" or "models" in any directory component triggers the sdk-tooling team
- Filename extensions are irrelevant unless part of conditions c/d/e

## Execution Checklist
- Split the path into components and identify the directory structure
- Check if the path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- Verify if the path starts with sdk/tests/ (condition b)
- Search for directory components matching generated, v2, or models (conditions c/d/e)
- If no conditions match, assign to default team (@example/core)

## Cautions
- Ensure conditions are evaluated in the specified order
- Verify that directory components are checked at any depth in the path
- The presence of multiple matching conditions still follows the evaluation order

Current observations and environment feedback always override this skill.