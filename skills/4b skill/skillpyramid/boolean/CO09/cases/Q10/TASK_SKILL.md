# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership for files based on their path structure, prioritizing directory components over filename extensions.

## Possible Strategies
1. Split the file path into components.
2. Check conditions in order: a (payments), b (tests), c (generated), d (v2), e (models), f (.py).
3. Use the first matching condition; default to core if none apply.

## Retrieved Lessons
- **CO-co09-h15**: Evaluates conditions a-f in strict order, prioritizing directory structure over filename.
- **CO-co09-h06**: Focuses on 'generated' directories, which may override other conditions.
- **path-based-team-assignment**: Ensures conditions are checked in sequence, with 'tests' taking precedence over 'generated'.

## Execution Checklist
- **Check condition b**: Does the path start with `sdk/tests/`?  
  ✅ Yes (`sdk/tests/orders/...`) → Team: `@example/quality`  
- **No further checks needed**: Condition b is the first true condition.

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- 'tests' directory overrides 'generated' in this case.
- Filename extensions (.py) are secondary to directory structure.
- Always verify against observed feedback, as the environment may override logic.

Current observations and environment feedback always override this skill.