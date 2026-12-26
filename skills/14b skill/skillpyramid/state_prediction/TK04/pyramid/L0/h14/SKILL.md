---
name: state-prediction-tk04-h14
description: |
  Skill: Valve Action Rules from Trajectory H14
---

### Skill: Valve Action Rules from Trajectory H14

**Supported Rules:**
- **V1 (A-B)**: When **A < B** (LOW), increase **B** by 1.  
  *Evidence*: Step 2: `[6,8,12,4]` → `[6,9,12,4]` (B +1).  
- **V2 (B-C)**: When **B < C** (LOW), increase **D** by 1.  
  *Evidence*: Step 1: `[6,8,12,3]` → `[6,8,12,4]` (D +1); Step 7: `[6,7,12,7]` → `[6,7,12,8]` (D +1).  
- **V3 (C-D)**: When **C > D** (HIGH), decrease **B** by 1 and increase **D** by 1.  
  *Evidence*: Steps 3, 5, 6: `[6,9,12,4]` → `[6,8,12,5]`, `[6,9,12,5]` → `[6,8,12,6]`, `[6,8,12,6]` → `[6,7,12,7]` (B -1, D +1).  

**Unresolved Cases:**  
- No observations for **V1** when **A > B** (HIGH) or **A = B** (EQUAL).  
- No observations for **V2** when **B > C** (HIGH) or **B = C** (EQUAL).  
- No observations for **V3** when **C < D** (LOW) or **C = D** (EQUAL).  

**Conclusion:** The rules above apply to the observed conditions in trajectory H14. Other cases remain untested and cannot be ruled out.
