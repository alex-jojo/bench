---
name: state-prediction-tk12-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):** When A is **LOW** compared to B (A < B), the change vector is `[-1, 0, 1, 0]`.  
  *Evidence:* Step 5 (before: [5,7,7,4] → after: [4,7,8,4]).

- **V2 (B-C):**  
  - When B is **EQUAL** to C (B = C), the change vector is `[0, 0, 1, 0]`.  
    *Evidence:* Step 2 (before: [5,6,6,5] → after: [5,6,7,5]).  
  - When B is **LOW** compared to C (B < C), the change vector is `[0, 0, 1, -1]`.  
    *Evidence:* Step 3 (before: [5,6,7,5] → after: [5,6,8,4]).

- **V3 (C-D):**  
  - When C is **EQUAL** to D (C = D), the change vector is `[0, 0, 1, 0]`.  
    *Evidence:* Step 1 (before: [5,6,5,5] → after: [5,6,6,5]).  
  - When C is **HIGH** compared to D (C > D), the change vector is `[0, 1, -1, 0]`.  
    *Evidence:* Step 4 (before: [5,6,8,4] → after: [5,7,7,4]).

**Unresolved Cases:**  
- Other comparison cases (e.g., B > C for V2, A = B for V1, C < D for V3) are untested in this trajectory.  
- No evidence rules out alternative deltas for unobserved cases.  

**Applicability:**  
These rules are supported by the trajectory H01. Use them for similar scenarios but treat untested cases as uncertain.
