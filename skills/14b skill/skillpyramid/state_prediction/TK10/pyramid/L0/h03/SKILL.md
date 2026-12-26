---
name: state-prediction-tk10-h03
description: |
  Observed Skill for Valve Actions
---

### Observed Skill for Valve Actions

**Supported Rules:**
- **V1 (A-B):**  
  - *LOW (A < B):* Decreases B by 1, increases D by 1.  
    *(Observed in steps 1, 3, 6 of trajectory H03.)*  
  - *EQUAL (A = B):* Increases B by 1, leaves others unchanged.  
    *(Observed in steps 5, 7 of H03.)*  
- **V3 (C-D):**  
  - *LOW (C < D):* Decreases D by 1.  
    *(Observed in step 2 of H03.)*  
- **V2 (B-C):**  
  - *LOW (B < C):* Increases D by 1.  
    *(Observed in step 4 of H03.)*  

**Unresolved Cases:**  
- **V1 (HIGH, A > B):** No evidence in H03.  
- **V2 (EQUAL, HIGH):** No evidence in H03.  
- **V3 (EQUAL, HIGH):** No evidence in H03.  

**Applicability:**  
The observed rules apply to the comparison cases and valves tested in H03. Other cases remain untested and cannot be generalized from this trajectory alone.  

**Trajectory Evidence:**  
- **H03:** Confirms changes for V1 (LOW, EQUAL), V3 (LOW), and V2 (LOW).  
- **No contradiction** in observed outcomes.
