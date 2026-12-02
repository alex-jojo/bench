---
name: state-prediction-tk01-h04
description: |
  Provisional Skill for Valve Actions in Trajectory H04
---

### Provisional Skill for Valve Actions in Trajectory H04

**Supported Rules:**
- **V1 (A vs B):**  
  When **A > B (HIGH)**, the changes are:  
  - A: +1  
  - B: 0  
  - C: +1  
  - D: 0  
  *Observed in steps 1 and 5 of H04.*

- **V3 (C vs D):**  
  - **C = D (EQUAL):** D increases by 1.  
    *Observed in steps 2 and 6 of H04.*  
  - **C < D (LOW):** A decreases by 1, C decreases by 1, D increases by 1.  
    *Observed in step 3 of H04.*

- **V2 (B vs C):**  
  When **B < C (LOW):** B decreases by 1, C increases by 1, D decreases by 1.  
  *Observed in step 4 of H04.*

**Unresolved Cases:**  
- V1 in **EQUAL** or **LOW** comparisons (A = B or A < B).  
- V2 in **HIGH** (B > C) or **EQUAL** (B = C).  
- V3 in **HIGH** (C > D).  

These untested scenarios remain possible and are not ruled out by the evidence. The rules above are derived directly from the observed steps in H04.
