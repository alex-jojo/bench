# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of four tanks [A, B, C, D] after opening a single valve (V1/V2/V3) based on the comparison between its connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's connected tanks (V1: A/B, V2: B/C, V3: C/D).  
2. Determine the comparison result (HIGH if left > right, EQUAL if equal, LOW if left < right).  
3. Apply the valve's fixed effect based on the comparison type.  
4. Update all affected tanks simultaneously and clamp values to ≥0.  

## Retrieved Lessons
- **V3 (C, D) HIGH**: C decreases by -1, D increases by +1 (confirmed in multiple skills).  
- **Clamping**: Ensure no tank level drops below zero.  
- **Unverified Cases**: V3's LOW case may have conflicting rules, but this scenario uses HIGH.  

## Execution Checklist
- **Step 1**: Confirm valve is V3 (connected to C and D).  
- **Step 2**: Compare C (6) and D (3). Since 6 > 3, comparison is HIGH.  
- **Step 3**: Apply V3 HIGH rule: C = 6 - 1 = 5, D = 3 + 1 = 4.  
- **Step 4**: A and B remain unchanged (4, 9).  
- **Step 5**: Final levels [4, 9, 5, 4].  

## Cautions
- Assumes fixed valve effects per comparison.  
- Validate that changes are applied to correct tanks.  
- Unverified cases (e.g., V3 LOW) require further data.  
- Current observations override skill logic.