# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path using the repository's CODEOWNERS policy conditions.

## Possible Strategies
Evaluate the file path against the ordered conditions (b, then c/d/e, then default) to map to the correct team label.

## Retrieved Lessons
- Condition b (path starts with `sdk/tests/`) maps to `@example/quality` (CO-co07-h14, CO-co07-h02).
- `v2` directories (condition d) do not override condition b if it is already true (CO-co07-h06).
- The presence of `models` (condition e) is irrelevant here as condition b is satisfied.

## Execution Checklist
1. Check if the path starts with `sdk/tests/` (condition b).  
   - Path: `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` → **True**.  
   - Team: `@example/quality`.  

2. Verify no higher-priority conditions (c, d, e) override condition b.  
   - No `generated`, `models`, or `v2` directories override condition b in this case.  

3. Confirm filename does not trigger condition f (`.py`), as condition b is already satisfied.  

## Cautions
- Ensure path parsing is accurate and conditions are evaluated in strict order.  
- Discrepancies may require re-evaluation of condition prioritization if the correct label contradicts the hierarchy.  

Current observations and environment feedback always override this skill.