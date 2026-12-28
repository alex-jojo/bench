---
name: state-prediction-tk04-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules derived from trajectory H01 are:  
- **V1 (A/B comparison):**  
  - **HIGH (A > B):** Delta `[0, 0, 0, 0]` (step 4).  
- **V2 (B/C comparison):**  
  - **HIGH (B > C):** Delta `[1, -1, 1, 0]` (step 2).  
  - **LOW (B < C):** Delta `[0, 0, 0, +1]` (step 3).  
- **V3 (C/D comparison):**  
  - **EQUAL (C = D):** Delta `[0, 0, 0, +1]` (step 1).  
  - **LOW (C < D):** Delta `[1, 0, 1, -1]` (step 5).  

**Unresolved Cases:**  
- **V2 (EQUAL, B = C):** No evidence in the trajectory.  
- **V3 (HIGH, C > D):** No evidence in the trajectory.  

These untested cases may have different delta vectors, but the provided data confirms the rules for the tested scenarios. The trajectory H01 successfully achieves the goal, validating the applicability of the identified rules.
