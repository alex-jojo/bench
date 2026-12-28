---
name: state-prediction-tk06-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the provided trajectory (ID: H05), the following rules govern valve actions and their effects on tank levels:  

1. **Valve V2 (B and C):**  
   - **Comparison Case: LOW (B < C)**:  
     - Delta vector: `[+1, 0, -1, -1]`  
     - Applied to all tanks, resulting in: A increases by 1, B remains unchanged, C decreases by 1, D decreases by 1.  
     - **Observation**: Step 1 (before: [9,5,8,7] → after: [10,5,7,6]).  
   - **Comparison Case: HIGH (B > C)**:  
     - Delta vector: `[0, 0, +1, -1]`  
     - Applied to all tanks, resulting in: B remains unchanged, C increases by 1, D decreases by 1.  
     - **Observation**: Step 4 (before: [10,7,6,6] → after: [10,7,7,5]).  

2. **Valve V3 (C and D):**  
   - **Comparison Case: HIGH (C > D)**:  
     - Delta vector: `[0, +1, -1, +1]`  
     - Applied to all tanks, resulting in: B increases by 1, C decreases by 1, D increases by 1.  
     - **Observation**: Step 2 (before: [10,5,7,6] → after: [10,6,6,7]).  
   - **Comparison Case: LOW (C < D)**:  
     - Delta vector: `[0, +1, 0, -1]`  
     - Applied to all tanks, resulting in: B increases by 1, C remains unchanged, D decreases by 1.  
     - **Observation**: Step 3 (before: [10,6,6,7] → after: [10,7,6,6]).  

**Unresolved Cases:**  
- **Valve V1 (A and B)**: No trajectory steps were observed, so its rules remain untested.  
- **Other comparison cases for V2/V3**: Rules derived from the given steps may not generalize to all possible comparisons (e.g., EQUAL for V2 or V3).  

**Key Inferences:**  
- The delta vector applies to all four tanks simultaneously, even for valves not directly assigned to a tank (e.g., V2 affects A and D in step 1).  
- The rules are based on a single example for each valve and comparison case, so they cannot be generalized to all scenarios.  

**Trajectory Evidence:**  
- **Step 1 (V2, LOW)**: Confirms delta [1, 0, -1, -1].  
- **Step 2 (V3, HIGH)**: Confirms delta [0, +1, -1, +1].  
- **Step 3 (V3, LOW)**: Confirms delta [0, +1, 0, -1].  
- **Step 4 (V2, HIGH)**: Confirms delta [0, 0, +1, -1].  

**Untested Possibilities:**  
- EQUAL comparison cases for V2/V3.  
- Valve V1 behavior.  
- Rules for other comparison outcomes not observed in the trajectory.  

This skill reflects the observed patterns but acknowledges limitations due to incomplete data.
