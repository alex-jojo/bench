# Valve Action Prediction for V1 LOW  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the final water levels of tanks [A, B, C, D] after opening valve V1 when the comparison between A and B is LOW (A < B).  

## Possible Strategies  
1. Identify the valve's connected tanks (A and B for V1).  
2. Confirm the comparison state (LOW) by checking if A < B.  
3. Apply the predefined change pattern for V1 LOW: **A decreases by 1**, **C increases by 1**, and **B and D remain unchanged** (based on state-prediction-tk05-h03 and state-prediction-tk05-h14).  
4. Clamp any negative values to zero.  

## Retrieved Lessons  
- **valve-action-comparison-based**: Valve effects depend on pairwise comparisons (HIGH/EQUAL/LOW). For V1 LOW, changes include A-1 and C+1.  
- **state-prediction-tk05-h06**: Confirms V1 LOW leads to A-1 and C+1.  
- **state-prediction-tk05-h09**: Notes V1 LOW may involve A-1 and C+1, though other trajectories show variations (e.g., B=0, D=0). However, these are untested in this context.  

## Execution Checklist  
1. **Verify Valve and Comparison**: Confirm the action is V1 and the comparison is LOW (A < B).  
2. **Apply Changes**:  
   - A = A - 1  
   - C = C + 1  
   - B and D remain unchanged  
3. **Clamp Values**: Ensure no tank level is below zero.  
4. **Output Result**: Return the updated levels [A', B, C', D].  

## Cautions  
- The change pattern (A-1, C+1) is derived from tested trajectories (e.g., h03, h14). Other skills (e.g., h09) suggest alternative patterns, but these are unconfirmed for this specific scenario.  
- If the environment feedback contradicts this pattern, switch to alternative rules or re-evaluate the comparison state.  

Current observations and environment feedback always override this skill.