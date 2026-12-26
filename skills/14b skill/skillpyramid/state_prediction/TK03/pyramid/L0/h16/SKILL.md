---
name: state-prediction-tk03-h16
description: |
  Skill: Valve Action Effects from Trajectory H16
---

### Skill: Valve Action Effects from Trajectory H16

**Observed Rules:**
- **V3 (C-D comparison):**  
  - **LOW (C < D):** `[-1, +1, +1, 0]` (A-1, B+1, C+1, D 0)  
    *Observed in step 1: [10,7,8,9] → [9,8,9,9]*  
  - **EQUAL (C = D):** `[-1, 0, -1, 0]` (A-1, B 0, C-1, D 0)  
    *Observed in step 2: [9,8,9,9] → [8,8,8,9]*  

- **V2 (B-C comparison):**  
  - **EQUAL (B = C):** `[-1, 0, -1, 0]` (A-1, B 0, C-1, D 0)  
    *Observed in step 3: [8,8,8,9] → [7,8,7,9]*  
  - **HIGH (B > C):** `[0, 0, 0, +1]` (A 0, B 0, C 0, D+1)  
    *Observed in step 4: [7,8,7,9] → [7,8,7,10]*  

**Unresolved Cases:**  
- **V3 with HIGH (C > D):** No evidence or contradiction in this trajectory.  
- **V2 with LOW (B < C):** No evidence or contradiction in this trajectory.  

**Applicability:**  
The observed deltas apply strictly to the comparison cases and valves tested in H16. Other scenarios remain untested and cannot be generalized from this data.  

**Evidence Source:**  
Trajectory H16, steps 1–4.
