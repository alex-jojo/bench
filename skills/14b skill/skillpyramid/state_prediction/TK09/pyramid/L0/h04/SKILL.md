---
name: state-prediction-tk09-h04
description: |
  Skill: Valve Action Rules from Trajectory H04
---

### Skill: Valve Action Rules from Trajectory H04

**Supported Rules:**
- **V1 (A-B comparison):**  
  - **LOW (A < B):** `[0, -1, -1, 0]`  
    *Observed in step 1: A=4, B=8 → B higher. After V1, B decreased by 1, C decreased by 1.*  
- **V2 (B-C comparison):**  
  - **HIGH (B > C):** `[0, +1, -1, +1]`  
    *Observed in steps 3, 6, 7: B=7/8/9, C=1/0/0 → B higher. After V2, B increased by 1, C decreased by 1, D increased by 1.*  
- **V3 (C-D comparison):**  
  - **LOW (C < D):** `[-1, 0, 0, +1]`  
    *Observed in steps 2, 4, 5, 8: C=1/0/0/0, D=6/7/9/12 → D higher. After V3, A decreased by 1, D increased by 1.*  

**Unresolved Cases:**  
- No observations for **EQUAL** comparisons (e.g., A=B, B=C, C=D) or **HIGH** for V1/V3.  
- No data on **LOW** for V2 (B < C).  

**Applicability:**  
- Rules apply only to the tested comparison cases. Other scenarios (e.g., V1 with A=B, V2 with B < C) remain untested and require further evidence.  

**Evidence Source:**  
- Trajectory H04 (steps 1–8). All changes align with the derived rules, confirming their validity in the observed contexts.
