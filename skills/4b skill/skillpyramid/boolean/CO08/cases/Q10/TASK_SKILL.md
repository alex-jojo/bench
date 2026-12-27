# Code Owner Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and naming conventions, following the prioritized conditions outlined in the task rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If condition b is not met, check for directories `generated` (c), `v2` (d), or `models` (e) at any depth.
3. If none of the above, check if the filename ends with `.py` (f). Default to `@example/core` if no conditions are met.

## Retrieved Lessons
- **CO-co08-h15**: Paths starting with `sdk/tests/` are assigned to `@example/quality` due to condition b taking precedence.
- **CO-co08-h01**: `v2` directories override other conditions, but this path contains `v1`, so condition d does not apply.
- **CO-co08-h13**: `models` directories (condition e) are evaluated only if earlier conditions (a, b, c, d) are false.

## Execution Checklist
- **Check path start**: Does the path begin with `sdk/tests/`?  
  ✅ Yes (`sdk/tests/orders/...`) → Assign `@example/quality`.
- **Verify directory components**:  
  - `generated` (c): Present, but condition b already applies.  
  - `models` (e): Present, but condition b already applies.  
  - `v2` (d): Not present (path has `v1`).  
- **Check filename**: Ends with `.py` (f), but condition b takes precedence.

## Cautions
- Conditions are evaluated in strict order (a > b > c > d > e > f).  
- `sdk/tests/` paths always override other conditions.  
- `v2` directories override all other conditions, but this path contains `v1`.  
- Use environment feedback to confirm final assignment, as historical feedback may vary.  

Current observations and environment feedback always override this skill.