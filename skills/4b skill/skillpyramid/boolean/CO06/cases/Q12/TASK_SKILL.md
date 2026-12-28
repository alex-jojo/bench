# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns teams to file paths using a rule-based approach with delegated path analysis.

## Possible Strategies
Evaluate the path against conditions a, b, c, d, e, f in order. Use the first true condition; if none, use the default. Conditions prioritize a, b, c, then default.

## Retrieved Lessons
- CO-co06-h05 (delegation to path-evaluation skill)
- CO-co06-h15 (path-evaluation logic)
- CO-co06-h01 (team-assignment-by-path usage)

## Execution Checklist
1. Check if path starts with `sdk/tests/` (condition b). If true, assign team based on this condition.
2. If not, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) directories at any depth. If found, assign team based on these conditions.
3. If none of the above, check if filename ends with `.py` (condition f). If true, assign team based on this condition.
4. If all conditions fail, default to `@example/core`.

## Cautions
- Ensure conditions are evaluated in order. Default applies only when all conditions are false.
- Avoid assuming specific mappings without condition validation.
- Current observations and environment feedback always override this skill.