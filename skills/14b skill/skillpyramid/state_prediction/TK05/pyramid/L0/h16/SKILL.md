---
name: state-prediction-tk05-h16
description: |
  Skill: Valve Action Rules from Trajectory H16
---

### Skill: Valve Action Rules from Trajectory H16

**Observed Rules:**
- **V1 (A-B)**: When **HIGH** (A > B), applies delta `[-1, +1, 0, +1]`.  
  *Evidence*: Step 3: `[10,3,6,6]` → `[9,4,6,7]` (A decreased, B increased, D increased).  

- **V2 (B-C)**: When **LOW** (B < C), applies delta `[+1, 0, +1, 0]`.  
  *Evidence*: Steps 2 and 4: `[9,3,5,6]` → `[10,3,6,6]` and `[9,4,6,7]` → `[10,4,7,7]` (A and C increased).  

- **V3 (C-D)**: When **EQUAL** (C = D), applies delta `[0, 0, 0, +1]`.  
  *Evidence*: Step 1: `[9,3,5,5]` → `[9,3,5,6]` (D increased).  

**Unresolved Cases:**  
- No evidence for **V1** in EQUAL or LOW cases.  
- No evidence for **V2** in HIGH (B > C) or EQUAL (B = C) cases.  
- No evidence for **V3** in HIGH (C > D) or LOW (C < D) cases.  

**Conclusion:**  
The trajectory confirms specific valve rules for observed comparison cases but leaves other scenarios untested. Future tasks should validate these rules against unobserved cases.  

---  
*Trajectory ID: H16*  
*Observations: Confirmed rules for V1-HIGH, V2-LOW, V3-EQUAL. Unresolved: All other valve-comparison combinations.*
