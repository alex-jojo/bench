# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1: A/B, V2: B/C, V3: C/D) based on the comparison between its assigned tanks (EQUAL, HIGH, LOW).

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).  
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).  
3. **Apply Delta Vector**: Use the delta vector specific to the valve and comparison case (e.g., V2 LOW → [0, -1, 0, 0]).  
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.  

## Retrieved Lessons
- **Valve V2 (B/C) LOW case**: Delta vector is [0, -1, 0, 0] (from `state-prediction-tk11-h09`).  
- **Tank updates**: Changes apply to all four tanks, even if the valve only affects two.  
- **Clamping**: Negative values are set to zero.  

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V2 in this case).  
2. **Compare Assigned Tanks**: For V2 (B/C), check if B < C (LOW).  
3. **Retrieve Delta Vector**: Use [0, -1, 0, 0] for V2 LOW.  
4. **Apply Delta**:  
   - A: 3 + 0 = 3  
   - B: 3 + (-1) = 2  
   - C: 6 + 0 = 6  
   - D: 3 + 0 = 3  
5. **Clamp Values**: All values are non-negative, so no changes needed.  

## Cautions
- Delta vectors for untested cases (e.g., V2 EQUAL, V3 LOW) may require further evidence.  
- Ensure the delta vector aligns with the valve’s assigned tanks.  
- Current environment feedback always overrides this skill.  

Current observations and environment feedback always override this skill.