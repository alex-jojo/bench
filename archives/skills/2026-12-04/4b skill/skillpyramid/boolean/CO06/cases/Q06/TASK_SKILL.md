# determine-file-team-ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership based on the file path's directory structure and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. If not, check if the path contains a `models` directory component (condition e).
3. If neither applies, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h04**: Paths starting with `sdk/tests/` are assigned to `@example/quality`.
- **CO-co06-h20**: Paths with a `models` directory component are assigned to `@example/core`.
- **CO-co06-h15**: Prioritize `sdk/tests/` paths over `models` directory checks.

## Execution Checklist
- **Check condition b**: Does the path start with `sdk/tests/`?  
  ✅ Yes (`sdk/tests/orders/...`) → Team is `@example/quality`.  
- **No further checks needed**: Condition b is the first true condition, so no other rules apply.

## Cautions
- Always evaluate conditions in order (a → b → c → d → e → f).  
- `sdk/tests/` paths override other conditions, including `models` directories.  
- If the path starts with `sdk/tests/`, the team is `@example/quality` regardless of other components.  

Current observations and environment feedback always override this skill.