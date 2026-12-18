# Valve Delta Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks. This skill applies delta vectors to all four tanks simultaneously, following fixed rules derived from observed patterns.

## Possible Strategies
1. **Identify the Valve**: Confirm the specified valve (V2 in this case).  
2. **Determine Comparison Case**: For V2 (B-C), compare B and C. Since B=6 and C=5, the comparison is **HIGH** (B > C).  
3. **Retrieve Delta Vector**: Use the rule for V2-HIGH from `state-prediction-tk01-h02` (delta = `[0, +1, -1, 0]`), which increases B and decreases C.  
4. **Apply Delta Vector**: Update all four tanks simultaneously:  
   - A: `max(0, 2 + 0) = 2`  
   - B: `max(0, 6 + 1) = 7`  
   - C: `max(0, 5 + (-1)) = 4`  
   - D: `max(0, 9 + 0) = 9`  

## Retrieved Lessons
- **Valve Delta Rules**: Derived from `state-prediction-tk01-h02`, which explicitly defines V2-HIGH as `[0, +1, -1, 0]`.  
- **Delta Application**: All tanks are updated simultaneously, with clamping to zero for negative values.  

## Execution Checklist
- **Confirm Valve**: Ensure action is V2.  
- **Validate Comparison**: Verify B > C (6 > 5).  
- **Apply Delta**: Use `[0, +1, -1, 0]` for V2-HIGH.  
- **Clamp Values**: Ensure no tank level is negative.  

## Cautions
- **Rule Consistency**: Conflicting delta vectors exist in retrieved skills (e.g., `state-prediction-tk01-h13` suggests `[0, +1, 0, +1]`). Prioritize rules from `state-prediction-tk01-h02` as it directly matches the observed comparison case.  
- **Clamping**: If any tank level drops below zero, set to zero.  
- **Unresolved Cases**: HIGH comparisons for other valves (V1, V3) lack explicit rules.  

Current observations and environment feedback always override this skill.