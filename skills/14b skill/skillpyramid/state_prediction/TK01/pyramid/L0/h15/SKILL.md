---
name: state-prediction-tk01-h15
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, increases **A** and **C** by 1 each.  
  *Evidence:* Trajectory H15 steps 3 and 8 (before: [8,3,9,8] → [9,3,10,8]; before: [10,0,14,5] → [11,0,15,5]).
- **V2 (B-C):** When **B < C (LOW)**, decreases **B** by 1, increases **C** by 1, and decreases **D** by 1.  
  *Evidence:* Trajectory H15 steps 2, 4, 5, 7 (e.g., before: [8,4,8,9] → [8,3,9,8]; before: [9,3,10,8] → [9,2,11,7]).
- **V3 (C-D):**  
  - When **C = D (EQUAL)**, increases **D** by 1.  
    *Evidence:* Trajectory H15 step 1 (before: [8,4,8,8] → [8,4,8,9]).  
  - When **C > D (HIGH)**, increases **A** and **C** by 1 each.  
    *Evidence:* Trajectory H15 step 6 (before: [9,1,12,6] → [10,1,13,6]).

**Unresolved Cases:**  
- **V1** in EQUAL or LOW comparison.  
- **V2** in HIGH (B > C) or EQUAL (B = C) comparison.  
- **V3** in LOW (C < D) comparison.  

**Note:** The observed rules apply to the specific comparison cases and valve actions in H15. Other scenarios (e.g., V2 affecting D in HIGH/EQUAL cases) remain untested.
