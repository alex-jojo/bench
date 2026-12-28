# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A reusable capability to evaluate file paths against predefined conditions to determine the correct team ownership.

## Possible Strategies
1. Analyze the file path for matching conditions (a, b, c, d, e, f) in order of precedence.
2. Apply the first matching condition, otherwise use the default.
3. Prioritize condition a (payments directory) over condition b (sdk/tests/ path).

## Retrieved Lessons
- path-based-team-assignment (path structure analysis)
- CO-co09-h18 (test file delegation)
- CO-co09-h06 (generated directory detection)

## Execution Checklist
1. Check if path starts with `sdk/tests/` (condition b). If true, check if directory after `sdk/tests/` is `payments` (condition a). 
2. If condition a is true, determine team from `payments` directory. 
3. If condition a is false, check for `generated` (c), `v2` (d), or `models` (e) in any directory. 
4. If none match, use default `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. 
- Prioritize condition a over b. 
- Verify path components at all depths for generated/v2/models matches. 
- Filename extensions are secondary to directory structure. 

Current observations and environment feedback always override this skill.