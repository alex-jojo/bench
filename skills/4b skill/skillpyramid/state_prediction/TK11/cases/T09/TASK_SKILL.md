# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1: A/B, V2: B/C, V3: C/D) based on a comparison case between its assigned tanks.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).  
2. **Determine Comparison Case**: Compare the assigned tanks (EQUAL, HIGH, LOW).  
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for the valve and comparison case.  
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Values**: Ensure no tank level is negative by clamping to zero.

## Retrieved Lessons
- **Valve V3 (C/D)**:  
  - **Comparison: LOW (C < D)** → Delta: `[0, 0, 0, 0]` (from `state-prediction-tk11-h09`).  
- **General Rules**: Delta vectors are applied to all tanks simultaneously, even if the valve only affects two tanks.  

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V3 (C/D).  
2. **Determine Comparison Case**:  
   - Current levels: C = 1, D = 9 → C < D → **LOW**.  
3. **Retrieve Delta Vector**:  
   - From `state-prediction-tk11-h09`: V3 LOW → Delta: `[0, 0, 0, 0]`.  
4. **Apply Delta**:  
   - A: 3 + 0 = 3  
   - B: 7 + 0 = 7  
   - C: 1 + 0 = 1  
   - D: 9 + 0 = 9  
5. **Clamp Values**: All values are non-negative, so no changes needed.  

## Cautions
- **Delta Consistency**: Ensure the retrieved delta vector matches the valve and comparison case.  
- **Unverified Rules**: Some delta vectors (e.g., V2 LOW) may conflict with valve assignments, but this case uses confirmed V3 LOW rules.  
- **Environment Feedback**: Always override this skill with current observations if discrepancies arise.  

Current observations and environment feedback always override this skill.