---
name: state-prediction-tk03-h08
description: |
  **Skill:**
---

**Skill:**  
The supported rules for valve operations are derived from the trajectory's steps:  

1. **V1 (A/B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[+1, 0, 0, 0]` (e.g., step 3: A=5→6, B=4→4).  

2. **V2 (B/C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, 0, +1]` (e.g., step 4: D=3→4).  

3. **V3 (C/D):**  
   - **Comparison: LOW (C < D)** → Delta: `[-1, +1, +1, 0]` (e.g., step 1: A=7→6, B=3→4).  
   - **Comparison: EQUAL (C = D)** → Delta: `[-1, 0, -1, 0]` (e.g., step 2: A=6→5, C=3→2).  

**Unresolved Cases:**  
- **V3 (C > D):** No evidence in the trajectory.  
- **V1 (EQUAL/LOW):** No tested scenarios.  
- **V2 (EQUAL/LOW):** No tested scenarios.  

**Evidence:**  
- Trajectory ID **H08** confirms these rules apply to the observed steps.  
- The final goal `[6,5,3,5]` is achieved via these deltas, earning a reward of 1.  

**Note:** Untested cases (e.g., V3 with C > D) remain unresolved and cannot be generalized.
