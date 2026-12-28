# Valve V2 High State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of four tanks after opening valve V2 with a HIGH comparison between tanks B and C, using established delta vectors from trajectory data.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V2 (assigned to tanks B and C).  
2. **Determine Comparison Case**: Compare B and C levels. If B > C, use HIGH; if equal, use EQUAL; if B < C, use LOW.  
3. **Retrieve Delta Vector**: Use the delta vector for V2 and HIGH comparison from validated trajectory data.  
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Negative Values**: Ensure no tank level drops below zero.  

## Retrieved Lessons
- **Valve Comparison Logic**: Use HIGH when B > C (as in this case).  
- **Delta Vector for V2 HIGH**: From `state-prediction-tk04-h11`, the delta is `[1, -1, 1, 0]`.  

## Execution Checklist
1. **Confirm Valve**: The action is V2.  
2. **Compare B and C**: B = 8, C = 3 → B > C → HIGH.  
3. **Apply Delta**:  
   - A: 2 + 1 = 3  
   - B: 8 + (-1) = 7  
   - C: 3 + 1 = 4  
   - D: 5 + 0 = 5  
4. **Validate Results**: All values are non-negative.  

## Cautions
- Assumes the delta vector `[1, -1, 1, 0]` is correct for V2 HIGH.  
- If the comparison case differs (e.g., LOW or EQUAL), use the corresponding delta from `state-prediction-tk04-h11` or other validated sources.  
- Trajectory data may contain inconsistencies (e.g., unexplained changes to non-assigned tanks), but this skill uses confirmed rules for HIGH comparisons.  

Current observations and environment feedback always override this skill.