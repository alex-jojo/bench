---
name: state-prediction-tk12-h18
description: |
  Skill: Valve Action Rules from Observed Trajectory H18
---

### Skill: Valve Action Rules from Observed Trajectory H18

**Supported Rules:**
- **V1 (A-B comparison):**  
  When **A > B (HIGH)**, apply delta `[-1, 0, +1, -1]`.  
  *Observed in steps 1 and 2 of H18.*  

- **V3 (C-D comparison):**  
  - When **C > D (HIGH)**, apply delta `[0, +1, -1, 0]`.  
    *Observed in step 3 of H18.*  
  - When **C = D (EQUAL)**, apply delta `[0, 0, +1, 0]`.  
    *Observed in step 4 of H18.*  

- **V2 (B-C comparison):**  
  When **B > C (HIGH)**, apply delta `[+1, -1, 0, -1]`.  
  *Observed in step 6 of H18.*  

**Unresolved Cases:**  
- No evidence for **V1** when A < B (LOW) or A = B (EQUAL).  
- No evidence for **V2** when B < C (LOW) or B = C (EQUAL).  
- No evidence for **V3** when C < D (LOW).  

**Conclusion:**  
The trajectory confirms specific valve rules for HIGH comparisons but does not test other cases. Apply observed deltas only for the confirmed comparison cases.
