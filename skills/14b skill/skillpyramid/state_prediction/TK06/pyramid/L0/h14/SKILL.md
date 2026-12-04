---
name: state-prediction-tk06-h14
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, increases **A** by 1, decreases **C** by 1, and increases **D** by 1.  
- **V2 (B-C):**  
  - When **B < C (LOW)**, increases **A** by 1, decreases **C** by 1, and decreases **D** by 1.  
  - When **B > C (HIGH)**, increases **C** by 1 and decreases **D** by 1.  
- **V3 (C-D):** When **C < D (LOW)**, increases **B** by 1 and decreases **D** by 1.  

**Applicability:**  
These rules apply to the observed cases in trajectory **H14**. For example:  
- **V1 HIGH** (step 7): A increased from 10→11, C decreased from 6→5, D increased from 5→6.  
- **V2 LOW** (steps 2, 4): A increased by 1, C decreased by 1, D decreased by 1.  
- **V2 HIGH** (step 6): C increased from 5→6, D decreased from 6→5.  
- **V3 LOW** (steps 1, 3, 5): B increased by 1, D decreased by 1.  

**Unresolved Cases:**  
- **V1 EQUAL** (A = B) and **V1 LOW** (A < B) are untested.  
- **V2 EQUAL** (B = C) and **V3 EQUAL** (C = D) are untested.  
- **V3 HIGH** (C > D) is untested.  

**Evidence:**  
Trajectory **H14** confirms the above rules. Other possibilities (e.g., EQUAL comparisons) remain unverified and could yield different results.
