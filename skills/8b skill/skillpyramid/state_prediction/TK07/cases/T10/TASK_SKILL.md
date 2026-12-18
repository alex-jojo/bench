# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case using predefined delta rules.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, or LOW).
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- **Valve V1 (A-B):** For a LOW comparison (A < B), the delta vector is [0, +1, -1, 0]. This means B increases by 1 and C decreases by 1.
- **Clamping Rule:** If any tank's level drops below zero after applying the delta, it is set to zero.

## Execution Checklist
1. **Identify Valve and Comparison Case:**  
   - Valve: V1  
   - Connected Tanks: A (2) and B (4)  
   - Comparison: LOW (A < B)  

2. **Retrieve Delta Vector:**  
   - Delta Vector for V1-LOW: [0, +1, -1, 0]  

3. **Apply Delta and Clamp Values:**  
   - A: 2 + 0 = 2  
   - B: 4 + 1 = 5  
   - C: 3 - 1 = 2  
   - D: 6 + 0 = 6  

4. **Final Levels:** [2, 5, 2, 6]

## Cautions
- Ensure the delta vector matches the specified valve and comparison case.
- Clamp all tank levels to zero if they become negative.
- This skill assumes predefined delta rules are accurate and applicable.