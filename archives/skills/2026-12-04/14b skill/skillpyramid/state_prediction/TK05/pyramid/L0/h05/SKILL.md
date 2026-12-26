---
name: state-prediction-tk05-h05
description: |
  Skill: Valve Action Outcomes from Trajectory H05
---

### Skill: Valve Action Outcomes from Trajectory H05

**Established Rules:**

- **V1 (A-B) when HIGH (A > B):**  
  Changes: `[A-1, B+1, C+0, D+1]`  
  *Observed in Step 1 of H05: Initial [5,2,2,10] → After [4,3,2,11].*

- **V3 (C-D) when LOW (C < D):**  
  Changes: `[A+0, B-1, C+1, D+1]`  
  *Observed in Steps 2–3 of H05: Initial [4,3,2,11] → [4,2,3,12] and [4,1,4,13].*

- **V2 (B-C) when LOW (B < C):**  
  Changes: `[A+1, B+0, C+1, D+0]`  
  *Observed in Step 4 of H05: Initial [4,1,4,13] → After [5,1,5,13].*

**Unresolved Cases:**  
- No evidence for **V1** when A = B or B > A.  
- No evidence for **V2** when B = C or B > C.  
- No evidence for **V3** when C = D or C > D.  

**Applicability:**  
These rules apply **only to the observed comparison states** in H05. Other scenarios remain untested and require further observation.  

**Trajectory Evidence:**  
- H05 Steps 1–4 confirm the above changes for the specific comparison cases.  
- All changes adhere to the constraint: levels cannot drop below zero.
