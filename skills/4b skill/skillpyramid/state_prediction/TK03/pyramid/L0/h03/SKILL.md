---
name: state-prediction-tk03-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H03 establishes the following rules for valve actions based on comparison cases:  

1. **V1 (A, B):**  
   - **HIGH (A > B):** Delta [ +1, 0, 0, 0 ] (A increases by 1, B remains same).  
   - **Unverified:** EQUAL or LOW cases not observed.  

2. **V2 (B, C):**  
   - **LOW (B < C):** Delta [ 0, -1, +1, 0 ] (B decreases by 1, C increases by 1).  
   - **Unverified:** EQUAL or HIGH cases not observed.  

3. **V3 (C, D):**  
   - **HIGH (C > D):** Delta [ 0, 0, -1, 0 ] (C decreases by 1, D remains same).  
   - **Unverified:** EQUAL or LOW cases not observed.  

**Unresolved Cases:**  
- Other comparison cases (EQUAL, LOW, or HIGH for untested valves) cannot be determined from the given data.  
- The rules for V1, V2, V3 in untested comparison scenarios remain unknown.  

**Evidence:**  
- Trajectory H03 confirms V1’s HIGH case delta, V2’s LOW case delta, and V3’s HIGH case delta.  
- No steps in the trajectory involve EQUAL comparisons or other valve combinations.  

**Conclusion:**  
The rules derived from H03 are specific to the observed cases. Other scenarios require further data to validate.
