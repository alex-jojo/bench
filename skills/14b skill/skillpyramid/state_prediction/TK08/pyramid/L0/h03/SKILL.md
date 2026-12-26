---
name: state-prediction-tk08-h03
description: |
  Skill: Valve Action Rules from Trajectory H03
---

### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**
- **V1 (A-B):** When A is LOW relative to B (A < B), the change vector is `[0, -1, 0, +1]`.  
  *Evidence:* Step 4 (before: [5,8,8,8] → after: [5,7,8,9]).

- **V2 (B-C):** When B and C are EQUAL, the change vector is `[-1, -1, 0, 0]`.  
  *Evidence:* Step 6 (before: [4,7,7,10] → after: [3,6,7,10]).

- **V3 (C-D):**  
  - When C and D are EQUAL, the change vector is `[1, 0, 0, 0]`.  
    *Evidence:* Steps 1–3 (before: [2,8,8,8] → after: [3,8,8,8] etc.).  
  - When C is LOW relative to D (C < D), the change vector is `[-1, 0, -1, +1]`.  
    *Evidence:* Steps 5 and 7 (before: [5,7,8,9] → after: [4,7,7,10]; before: [3,6,7,10] → after: [2,6,6,11]).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for HIGH (A > B) or EQUAL (A = B) cases.  
- **V2 (B-C):** No evidence for HIGH (B > C) or LOW (B < C) cases.  
- **V3 (C-D):** No evidence for HIGH (C > D) cases.  

**Applicability:**  
These rules apply to the observed comparison cases in trajectory H03. Unresolved cases require further data to confirm or refute.
