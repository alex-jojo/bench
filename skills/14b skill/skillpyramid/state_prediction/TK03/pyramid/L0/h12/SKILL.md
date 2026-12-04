---
name: state-prediction-tk03-h12
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H12:**  
- **V1 (A & B):**  
  - If **A = B (EQUAL)**, A increases by 1, B decreases by 1.  
  - If **A > B (HIGH)**, A increases by 1, B remains unchanged.  
- **V2 (B & C):**  
  - If **B < C (LOW)**, B decreases by 1, C increases by 1.  
- **V3 (C & D):**  
  - If **C > D (HIGH)**, C decreases by 1, D remains unchanged.  

**Unresolved Cases:**  
- **V1** (LOW: A < B), **V2** (HIGH: B > C, EQUAL: B = C), **V3** (LOW: C < D, EQUAL: C = D) are untested and not ruled out.  

**Evidence:**  
- Trajectory H12 confirms the above rules via steps:  
  - Step 1 (V1, EQUAL): [3,3,8,2] → [4,2,7,2]  
  - Step 2 (V1, HIGH): [4,2,7,2] → [5,2,7,2]  
  - Step 5 (V2, LOW): [5,2,5,2] → [4,1,6,2]  
  - Steps 3–4 (V3, HIGH): [5,2,7,2] → [5,2,5,2]  

**Note:** This skill applies to the current instance but does not generalize beyond the observed comparisons and valve actions in H12.
