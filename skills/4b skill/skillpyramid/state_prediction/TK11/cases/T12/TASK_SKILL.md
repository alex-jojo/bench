# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1: A/B, V2: B/C, V3: C/D) based on a comparison between its assigned tanks.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).  
2. **Determine Comparison Case**: Compare the assigned tanks (EQUAL, HIGH, LOW) using their current levels.  
3. **Retrieve Delta Vector**: Use the rule table from `state-prediction-tk11-h10` to find the delta vector for the valve and comparison case.  
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.  
5. **Clamp Values**: Ensure all tank levels are nonnegative (set to 0 if negative).  

## Retrieved Lessons
- **Valve V3 (C/D)**: For **HIGH** (C > D), delta vector is `[0, -1, -1, 0]` (from `state-prediction-tk11-h10`).  
- **Clamping**: Negative values are clamped to 0 (as per problem rules).  
- **Consistency**: Delta vectors are applied uniformly across all tanks.  

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is V3 (C/D).  
2. **Compare Tanks**: Check if C > D (HIGH).  
3. **Apply Delta**:  
   - A: `9 + 0 = 9`  
   - B: `0 + (-1) = -1 → 0`  
   - C: `10 + (-1) = 9`  
   - D: `7 + 0 = 7`  
4. **Output Result**: Final levels `[9, 0, 9, 7]`.  

## Cautions
- Only use delta vectors from `state-prediction-tk11-h10` for V3 HIGH cases.  
- Ensure clamping to 0 is applied to all tanks.  
- If comparison cases are unresolved (e.g., V3 LOW), further evidence is needed.  

Current observations and environment feedback always override this skill.