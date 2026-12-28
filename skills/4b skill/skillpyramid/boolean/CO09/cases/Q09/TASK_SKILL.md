# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using predefined conditions.

## Possible Strategies
1. Split the path into components and evaluate conditions in order of priority (a > b > c > d > e > f)
2. Check if the path starts with "sdk/tests/payments/" (condition a)
3. If not, check if the path starts with "sdk/tests/" (condition b)
4. If not, check for "generated" directory (condition c)
5. If not, check for "v2" directory (condition d)
6. If not, check for "models" directory (condition e)
7. If not, check if filename ends with ".py" (condition f)
8. Use default "@example/core" if none match

## Retrieved Lessons
- Condition a takes precedence over condition b
- "payments" directory must be immediately after "sdk/tests/"
- "models" directory in any depth satisfies condition e
- Filename extension is secondary to directory structure

## Execution Checklist
- Split path into components: ["sdk", "tests", "payments", "v1", "custom", "models", "test_refund.py"]
- Check if "payments" is immediately after "sdk/tests/": YES (satisfies condition a)
- No need to check subsequent conditions
- Assign team: @example/payments

## Cautions
- Always evaluate conditions in strict order
- Verify "payments" directory is immediately after "sdk/tests/"
- "generated", "v2", and "models" can appear at any depth
- Filename extensions are secondary to directory structure
- Conflicting conditions should be resolved by priority hierarchy

Current observations and environment feedback always override this skill.