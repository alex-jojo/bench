---
name: state-prediction-tk08-h04
description: |
  Skill: Valve Action Rules from Trajectory H04
---

### Skill: Valve Action Rules from Trajectory H04

**Observed Rules:**
- **V1 (A-B)**: When **A < B (LOW)**, apply `[0, -1, 0, +1]`.  
  *Evidence*: Steps 1, 3, 6, 7 (A < B → B decreases, D increases).  
- **V2 (B-C)**: When **B > C (HIGH)**, apply `[-1, +1, -1, 0]`.  
  *Evidence*: Steps 2, 5 (B > C → A decreases, B increases, C decreases).  
- **V3 (C-D)**: When **C < D (LOW)**, apply `[-1, 0, -1, +1]`.  
  *Evidence*: Steps 4, 8 (C < D → A decreases, C decreases, D increases).  

**Unresolved Cases:**  
- **V1 (A > B)**, **V2 (B < C)**, **V3 (C > D)**: No observations in this trajectory.  
  *No evidence to confirm or rule out these cases.*  

**Applicability:**  
These rules apply to the comparison states observed in H04. Other scenarios (e.g., V1 in HIGH) require further testing.  

**Trajectory ID**: H04.
