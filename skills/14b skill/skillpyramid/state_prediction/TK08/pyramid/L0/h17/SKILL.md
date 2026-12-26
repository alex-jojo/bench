---
name: state-prediction-tk08-h17
description: |
  Skill: Valve Action Rules from Observed Trajectory H17
---

### Skill: Valve Action Rules from Observed Trajectory H17

**Supported Rules:**
- **V1 (A-B valve):**  
  - *Case: LOW (A < B)* → `[A:0, B:-1, C:0, D:+1]`  
    Observed in step 1 (before: [4,6,8,4] → after: [4,5,8,5]) and step 4 (before: [3,4,8,4] → after: [3,3,8,5]).

- **V3 (C-D valve):**  
  - *Case: HIGH (C > D)* → `[A:-1, B:0, C:0, D:-1]`  
    Observed in step 2 (before: [4,5,8,5] → after: [3,5,8,4]) and step 5 (before: [3,3,8,5] → after: [2,3,8,4]).

- **V2 (B-C valve):**  
  - *Case: LOW (B < C)* → `[A:0, B:-1, C:0, D:0]`  
    Observed in step 3 (before: [3,5,8,4] → after: [3,4,8,4]).

**Unresolved Cases:**
- No evidence for **V1** in HIGH (A > B) or EQUAL (A = B) cases.  
- No evidence for **V2** in HIGH (B > C) or EQUAL (B = C) cases.  
- No evidence for **V3** in LOW (C < D) or EQUAL (C = D) cases.  

**Applicability:**  
These rules apply only to the specific comparison cases observed in trajectory H17. Other scenarios (e.g., V2 with B ≥ C) remain untested and require further data to confirm.  

**Citations:**  
- V1 LOW: Steps 1, 4 of H17.  
- V3 HIGH: Steps 2, 5 of H17.  
- V2 LOW: Step 3 of H17.
