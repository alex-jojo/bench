---
name: state-prediction-tk12-h11
description: |
  Skill: Valve Action Effects from Trajectory H11
---

### Skill: Valve Action Effects from Trajectory H11

**Established Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** Delta = `[-1, 0, +1, -1]`  
    *(Observed in step 2: A=6→5, B=5→5, C=4→5, D=4→3)*  
  - **EQUAL (A = B):** Delta = `[-1, 0, 0, 0]`  
    *(Observed in step 3: A=5→4, B=5→5, C=5→5, D=3→3)*  
  - **LOW (A < B):** Delta = `[-1, 0, +1, 0]`  
    *(Observed in step 4: A=4→3, B=5→5, C=5→6, D=3→3)*  

- **V3 (C-D):**  
  - **HIGH (C > D):** Delta = `[0, +1, -1, 0]`  
    *(Observed in step 1: A=6→6, B=4→5, C=5→4, D=4→4)*  

**Unresolved Cases:**  
- **V3 (C-D):** No evidence for EQUAL (C=D) or LOW (C < D) cases.  
- **V2 (B-C):** No observations in this trajectory.  

**Evidence Source:**  
Trajectory `H11` confirms the above rules for V1 and V3 in specific comparison cases. Other possibilities remain untested.
