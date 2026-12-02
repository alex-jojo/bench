---
name: state-prediction-tk01-h12
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A-B):** When **A is LOW** compared to B (A < B), opening V1 decreases A by 1, increases B by 1, decreases C by 1, and leaves D unchanged.  
  *Observed in steps 3 and 4 of trajectory H12.*  
- **V2 (B-C):**  
  - When **B is LOW** compared to C (B < C), opening V2 decreases B by 1 and increases C by 1.  
    *Observed in step 2 of H12.*  
  - When **B is EQUAL** to C (B = C), opening V2 increases C by 1.  
    *Observed in step 5 of H12.*  
- **V3 (C-D):** When **C is EQUAL** to D (C = D), opening V3 increases D by 1.  
  *Observed in steps 1 and 6 of H12.*  

**Unresolved Cases:**  
- **V1 (A-B):** Effects when A is HIGH (A > B) or EQUAL (A = B) are untested.  
- **V2 (B-C):** Effects when B is HIGH (B > C) are untested.  

**Applicability:**  
These rules apply to the specific comparison states observed in trajectory H12. Other scenarios require further testing.  

**Evidence:**  
- Trajectory H12 steps 1–6 confirm the above patterns.  
- No contradictions in the observed changes.
