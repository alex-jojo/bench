---
name: state-prediction-tk09-h16
description: |
  Skill: Valve Action Outcomes from Trajectory H16
---

### Skill: Valve Action Outcomes from Trajectory H16

**Observed Rules:**
- **V2 (B-C comparison):**  
  When **B < C** (LOW), opening V2 increases **D by +1** (A, B, C unchanged).  
  *Evidence:* Steps 1–2 of H16 show D increases by 1 per V2 use in this case.  

- **V3 (C-D comparison):**  
  When **C < D** (LOW), opening V3 decreases **A by -1** and increases **D by +1** (B, C unchanged).  
  *Evidence:* Steps 3–4 of H16 show A decreases by 1 and D increases by 1 per V3 use in this case.  

**Unresolved Cases:**  
- No evidence exists for **V2** in **HIGH** (B > C) or **EQUAL** (B = C) cases.  
- No evidence exists for **V3** in **HIGH** (C > D) or **EQUAL** (C = D) cases.  

**Applicability:**  
These rules apply only to the specific **LOW** comparison cases observed in H16. Other scenarios require further testing.  

**Note:** The trajectory’s goal ([9,2,7,14]) was not reached, likely due to untested rules (e.g., adjusting B or C) or insufficient steps.
