# Valve V3 High Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of four tanks [A, B, C, D] after opening valve V3 with a HIGH comparison between its connected tanks (C and D).

## Possible Strategies
1. Identify the tanks affected by V3 (C and D).  
2. Compare C and D levels to determine the comparison result (HIGH, EQUAL, LOW).  
3. Apply V3's effect based on the comparison:  
   - **HIGH**: Increase the higher tank (C) by +1, leave the lower tank (D) unchanged.  
   - **EQUAL**: Increase the second tank (D) by +1, leave the first tank (C) unchanged.  
   - **LOW**: Decrease the lower tank (D) by -1, increase the higher tank (C) by +1.  
4. Clamp all tank levels to zero if they drop below zero.  
5. Update the tank levels accordingly.  

## Retrieved Lessons
- **valve-driven-tank-state-prediction-framework**: Use comparison-based valve effects (HIGH, EQUAL, LOW) to determine tank changes.  
- **valve-driven-tank-state-prediction**: Apply fixed tank changes per comparison (e.g., +1 to higher tank for HIGH).  
- **state-prediction-tk01-h11**: Confirm V3's HIGH case (untested in trajectory but inferred from framework rules).  

## Execution Checklist
- **Input**: Current tank levels [A, B, C, D] and valve action (V3).  
- **Step 1**: Identify V3's connected tanks (C and D).  
- **Step 2**: Compare C (6) and D (2). Since C > D, comparison is HIGH.  
- **Step 3**: Apply V3's HIGH effect: C += 1 (6 → 7), D remains 2.  
- **Step 4**: Clamp all tanks (none below zero).  
- **Output**: Final levels [5, 7, 7, 2].  

## Cautions
- Ensure valve effect is correctly applied based on comparison.  
- No other valves are active.  
- If comparison results in untested cases (e.g., V3 HIGH in trajectory H11), follow framework rules.  
- Always clamp tank levels to zero if negative.  
Current observations and environment feedback always override this skill.