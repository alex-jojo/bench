---
name: state-prediction-tk05-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[A-1, B+1, C+0, D+1]`  
  - **EQUAL (A = B):** `[A-1, B+1, C+0, D+0]`  
  - **LOW (A < B):** `[A-1, B+0, C+1, D+0]`  
  *(Observed in steps 2, 4, 5 of trajectory H01)*  

- **V2 (B-C):**  
  - **HIGH (B > C):** `[A+0, B+0, C+1, D+0]`  
  *(Observed in step 1 of trajectory H01)*  

- **V3 (C-D):**  
  - **LOW (C < D):** `[A+0, B+0, C+1, D+1]`  
  *(Observed in step 3 of trajectory H01)*  

**Unresolved Cases:**  
- V2 (B-C) in **EQUAL** or **LOW** comparison cases.  
- V3 (C-D) in **HIGH** or **EQUAL** comparison cases.  

**Evidence:**  
Trajectory H01 confirms the above rules for V1, V2, and V3 under specific comparison cases. Other scenarios remain untested and require further observation.  

**Note:** The changes for V1 in HIGH/EQUAL/LOW cases include non-targeted tanks (e.g., D in HIGH case), suggesting broader system dynamics beyond direct valve connections.
