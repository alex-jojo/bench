---
name: state-prediction-tk12-h13
description: |
  Skill: Valve Behavior from Trajectory H13
---

### Skill: Valve Behavior from Trajectory H13

**Observed Rules:**
- **V1 (A-B):**  
  - When **EQUAL** (A = B), opening V1 decreases **A by 1** and leaves **B unchanged**.  
  - When **LOW** (A < B), opening V1 decreases **A by 1** and leaves **B unchanged**.  
  *(Tested in steps 3 and 6 of H13.)*

- **V3 (C-D):**  
  - When **HIGH** (C > D), opening V3 decreases **C by 1** and leaves **D unchanged**.  
  - When **EQUAL** (C = D), opening V3 increases **C by 1** and leaves **D unchanged**.  
  *(Tested in steps 1, 2, 4, and 5 of H13.)*

**Unresolved Cases:**  
- **V1 (A-B):** No data for **HIGH** (A > B) scenarios.  
- **V3 (C-D):** No data for **LOW** (C < D) scenarios.  

**Applicability:**  
These rules apply to the observed comparisons in H13. Other scenarios (e.g., V1 when A > B, V3 when C < D) are untested and require further evidence.  

**Citations:**  
- Trajectory H13 steps 1–6 confirm the above patterns.  
- The goal [6,10,6,4] was not reached, but intermediate steps align with the derived rules.
