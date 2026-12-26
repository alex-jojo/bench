---
name: state-prediction-tk03-h09
description: |
  Skill: Valve Action Rules from Observed Trajectory H09
---

### Skill: Valve Action Rules from Observed Trajectory H09

**Supported Rules:**
- **V1 (A-B)**:
  - **HIGH (A > B)**: Increases A by 1, others unchanged.  
    *Observed in steps 5,6 (e.g., [8,6,4,6] → [9,6,4,6]).*
  - **EQUAL (A = B)**: Increases A by 1, decreases B and C by 1.  
    *Observed in steps 2,4 (e.g., [7,7,5,6] → [8,6,4,6]).*

- **V3 (C-D)**:
  - **EQUAL (C = D)**: Decreases A and C by 1.  
    *Observed in step 1 (e.g., [8,7,6,6] → [7,7,5,6]).*
  - **LOW (C < D)**: Decreases A and D by 1, increases B and C by 1.  
    *Observed in steps 3,7,8 (e.g., [8,6,4,6] → [7,7,5,6]).*

**Unresolved Cases:**
- **V1 (A-B)**: **LOW (A < B)** is untested in this trajectory.  
- **V3 (C-D)**: **HIGH (C > D)** is untested in this trajectory.  
- **V2 (B-C)**: No observations for any comparison case.  

**Applicability:**  
The rules above apply to the observed cases in trajectory H09. Unresolved cases (e.g., V1 LOW, V3 HIGH, V2) remain unconfirmed and require further testing.
