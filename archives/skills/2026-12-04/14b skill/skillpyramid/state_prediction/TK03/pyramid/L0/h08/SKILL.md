---
name: state-prediction-tk03-h08
description: |
  Skill: Valve Effect Rules from Trajectory H08
---

### Skill: Valve Effect Rules from Trajectory H08

**Supported Rules:**
- **V1 (A-B):**  
  - If **A > B (HIGH)**, opening V1 increases **A by +1**, others unchanged.  
  - *Evidence:* Step 3 (before [5,4,2,3] → after [6,4,2,3]), Step 5 (before [6,4,2,4] → after [7,4,2,4]).

- **V2 (B-C):**  
  - If **B > C (HIGH)**, opening V2 increases **D by +1**, others unchanged.  
  - *Evidence:* Step 4 (before [6,4,2,3] → after [6,4,2,4]), Step 7 (before [6,5,3,4] → after [6,5,3,5]).

- **V3 (C-D):**  
  - If **C < D (LOW)**, opening V3: **A-1, B+1, C+1, D 0**.  
    *Evidence:* Step 1 (before [7,3,2,3] → after [6,4,3,3]).  
  - If **C == D (EQUAL)**, opening V3: **A-1, B 0, C-1, D 0**.  
    *Evidence:* Step 2 (before [6,4,3,3] → after [5,4,2,3]).

**Unresolved Cases:**  
- No data on **V1** when A is **LOW** or **EQUAL** to B.  
- No data on **V2** when B is **EQUAL** or **LOW** to C.  
- No data on **V3** when **C > D (HIGH)**.  

**Applicability:**  
These rules apply to the observed comparison states in the trajectory. Unobserved cases remain untested and cannot be ruled out.
