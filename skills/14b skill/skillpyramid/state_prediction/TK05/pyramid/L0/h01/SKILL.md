---
name: state-prediction-tk05-h01
description: |
  Provisional Skill: Valve Action Patterns from Trajectory H01
---

### Provisional Skill: Valve Action Patterns from Trajectory H01

**Observed Rules:**
- **V1 (A ↔ B):**
  - **HIGH (A > B):** Decrease A by 1, increase B by 1.  
    *(Observed in step 2: [5,4,4,7] → [4,5,4,8])*  
  - **EQUAL or LOW (A ≤ B):** Decrease A by 1, leave B unchanged.  
    *(Observed in steps 4 and 5: [4,4,5,9] → [3,4,5,9]; [3,4,5,9] → [2,4,6,9])*  

- **V2 (B ↔ C):**  
  - **HIGH (B > C):** Increase C by 1, leave B unchanged.  
    *(Observed in step 1: [5,4,3,7] → [5,4,4,7])*  

- **V3 (C ↔ D):**  
  - **LOW (C < D):** Increase both C and D by 1.  
    *(Observed in step 3: [4,5,4,8] → [4,4,5,9])*  

**Unresolved Cases:**  
- V1's behavior when **EQUAL** (step 4) contradicts intuitive balancing logic (e.g., why not increase A or leave both unchanged?).  
- V3's action for **LOW** (step 3) increases both tanks, which is unexplained by standard balancing rules. These may be specific to this instance or require further data.  

**Applicability:**  
These rules apply to the observed comparisons in trajectory H01. They are not generalizable without additional evidence.  

**Trajectory ID:** H01  
**Key Observations:**  
- V1 consistently decreases A by 1, with B increasing only when A > B.  
- V2 increases C by 1 only when B > C.  
- V3 increases both C and D by 1 when C < D.  

**Limitations:**  
- No data on V1's behavior for **EQUAL** or **LOW** comparisons beyond this trajectory.  
- No data on V2 or V3 for **EQUAL** or other comparison states.
