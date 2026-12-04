---
name: state-prediction-tk02-h05
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V3 (C-D):**  
  - If **C = D (EQUAL)**, opening V3 decreases A and B by 1, increases C by 1, and leaves D unchanged. *(Observed in step 2 of H05)*  
  - If **C > D (HIGH)**, opening V3 increases C by 1, with no changes to A, B, or D. *(Observed in steps 3–4 of H05)*  

- **V2 (B-C):**  
  - If **B > C (HIGH)**, opening V2 decreases A by 1, with no changes to B, C, or D. *(Observed in step 1 of H05)*  

**Applicability:**  
These rules apply when the specified valve is opened **exactly once** and the comparison between its assigned tanks matches the observed condition (EQUAL or HIGH).  

**Unresolved Cases:**  
- **V3 (C-D):** Effects for **C < D (LOW)** are untested.  
- **V2 (B-C):** Effects for **B = C (EQUAL)** or **B < C (LOW)** are untested.  

**Evidence:**  
- Trajectory H05 confirms the rules for V3 (EQUAL and HIGH) and V2 (HIGH).  
- No evidence contradicts these rules.  

**Note:** A single trajectory cannot establish universal rules, but these patterns are supported by the observed transitions.
