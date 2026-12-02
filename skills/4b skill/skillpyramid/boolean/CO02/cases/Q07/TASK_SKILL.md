# determine-team-from-test-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path under `sdk/tests/` directories using path-based rules and shared logic.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).  
2. If true, check if the directory immediately after `sdk/tests/` is `payments` (condition a).  
3. If condition a is satisfied, assign team `@example/payments`.  
4. If condition a is not satisfied, check for `generated`, `v2`, or `models` directories (conditions c, d, e) at any depth.  
5. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co02-h08**: Delegates team determination for `sdk/tests/` paths using shared logic.  
- **CO-co02-h20**: Handles `sdk/tests/payments/` directories by prioritizing `payments` as the module.  
- **CO-co02-h03**: Uses shared `payments-core-logic` for paths under `sdk/src/` or `sdk/tests/`.

## Execution Checklist
- **Check path starts with `sdk/tests/`**: Yes (path is `sdk/tests/payments/...`).  
- **Check directory after `sdk/tests/` is `payments`**: Yes (`payments` is the immediate directory).  
- **Assign team**: `@example/payments` (condition a takes precedence).  
- **No need to check other conditions**: Since condition a is satisfied, other conditions (c, d, e) are irrelevant here.  

## Cautions
- Always evaluate conditions in order (b → a → c/d/e → default).  
- Prioritize `payments` directory checks (condition a) over other conditions.  
- Ensure the path is parsed correctly, avoiding conflicts between conditions.  

Current observations and environment feedback always override this skill.