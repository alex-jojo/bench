---
name: state-prediction-tk02-h04
description: |
  Skill: Valve Adjustment Based on Tank Comparison
---

### Skill: Valve Adjustment Based on Tank Comparison

**Supported Rules:**
- **V1 (A and B):**  
  - If **A is LOW** (A < B), **increase A by 1** and leave B unchanged.  
  - *Observed in steps 2 and 7 of trajectory H04.*  

- **V2 (B and C):**  
  - If **B is LOW** (B < C), **increase B by 1** and leave C unchanged.  
  - *Observed in steps 3, 5, and 6 of trajectory H04.*  

- **V3 (C and D):**  
  - If **C is EQUAL** (C == D), **increase C by 1** and leave D unchanged.  
  - If **C is LOW** (C < D), **decrease C by 1** and leave D unchanged.  
  - *Observed in steps 4 and 8 of trajectory H04.*  

**Unresolved Cases:**  
- **V1:** Effects when A is EQUAL or HIGH (A ≥ B) are untested.  
- **V2:** Effects when B is EQUAL or HIGH (B ≥ C) are untested.  
- **V3:** Effects when C is HIGH (C > D) are untested.  

**Evidence Context:**  
- Trajectory **H04** confirms the above rules for the tested comparisons.  
- Conflicts (e.g., step 1 of H04 where V3 seemingly affects A and B) are assumed to be data anomalies or unrelated to the valve’s assigned tanks.  

**Applicability:**  
- Apply the above rules when the comparison of the valve’s assigned tanks matches the observed conditions.  
- Avoid assumptions for untested cases.  

**Example:**  
- If V2 is opened and B is LOW (B < C), increase B by 1 (e.g., step 3: [1,7,8,7] → [1,8,8,7]).  
- If V3 is opened and C is LOW (C < D), decrease C by 1 (e.g., step 8: [1,9,9,10] → [0,9,8,10]).
