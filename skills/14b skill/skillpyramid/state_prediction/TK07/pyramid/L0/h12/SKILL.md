---
name: state-prediction-tk07-h12
description: |
  Skill: Valve Action Rules from Trajectory H12
---

### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**  
- **V1 (A-B):**  
  - *LOW (A < B):* `[0, -1, 0, 0]` (decrease B by 1).  
  - *EQUAL (A = B):* `[1, 1, 0, -1]` (increase A/B by 1, decrease D by 1).  
- **V2 (B-C):**  
  - *EQUAL (B = C):* `[-1, 0, 0, +1]` (decrease A by 1, increase D by 1).  
  - *LOW (B < C):* `[-1, +1, -1, 0]` (decrease A/C by 1, increase B by 1).  
- **V3 (C-D):**  
  - *LOW (C < D):* `[0, -1, 0, 0]` (decrease B by 1).  

**Unresolved Cases:**  
- No evidence for **V1 HIGH (A > B)**, **V2 HIGH (B > C)**, or **V3 EQUAL/HIGH** scenarios.  
- These cases remain untested and cannot be inferred from this trajectory.  

**Applicability:**  
- Rules apply only to the comparison states observed in **H12**.  
- Other trajectories may require re-evaluation of untested cases.  

**Citation:**  
- Trajectory `H12` provides evidence for the above rules.
