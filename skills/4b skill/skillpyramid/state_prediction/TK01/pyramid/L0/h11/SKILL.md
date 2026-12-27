---
name: state-prediction-tk01-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H11, the following rules are supported for valve actions and comparison cases:  

1. **V1 (A/B):**  
   - **EQUAL (A = B):** Delta = [0, +1, 0, 0] (B increases by 1).  
   - **LOW (A < B):** Delta = [-1, +1, 0, 0] (A decreases by 1, B increases by 1).  

2. **V2 (B/C):**  
   - **HIGH (B > C):** Delta = [0, +1, 0, 0] (B increases by 1).  

3. **V3 (C/D):**  
   - **EQUAL (C = D):** Delta = [0, 0, 0, +1] (D increases by 1).  
   - **LOW (C < D):** Delta = [0, 0, -1, +1] (C decreases by 1, D increases by 1).  

**Unresolved Cases:**  
- **V2 (B/C):** No data for EQUAL or LOW comparisons.  
- **V3 (C/D):** No data for HIGH comparisons.  
- **V1 (A/B):** No data for HIGH comparisons.  

**Trajectory Evidence:**  
- **Step 1 (V3, EQUAL):** C/D = 2/2 → D +1.  
- **Step 2 (V1, EQUAL):** A/B = 3/3 → B +1.  
- **Step 3 (V1, LOW):** A/B = 3/4 → A -1, B +1.  
- **Step 4 (V2, HIGH):** B/C = 5/1 → B +1.  
- **Step 6 (V3, LOW):** C/D = 1/5 → C -1, D +1.  

**Notes:**  
- Rules are derived from observed steps, but untested cases (e.g., V2 EQUAL/LOW, V3 HIGH, V1 HIGH) remain unresolved.  
- The trajectory’s final state [1,7,0,6] aligns with the rules applied during steps.
