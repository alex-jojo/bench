# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Parse the file path into components and identify the filename
2. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
3. If not, check if the path matches condition b (starts with sdk/tests)
4. If not, check for any directory components matching generated, v2, or models at any depth (condition c/d/e)
5. If none match, apply the default rule (filename ends with .py)

## Retrieved Lessons
- Prioritized condition evaluation with a/b/(c/d/e) hierarchy
- Directory component analysis with depth flexibility
- Strict priority order: a > b > c/d/e
- File extensions are not considered in this logic

## Execution Checklist
Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
Else, check if path starts with sdk/tests/ → if yes, select @example/quality
Else, check for any directory components matching generated, v2, or models at any depth → if found, select @example/sdk-tooling
Else, check if filename ends with .py → if yes, select @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- The default rule (filename ends with .py) only applies when all other conditions fail
- Nested directories must be evaluated for all conditions

Current observations and environment feedback always override this skill.