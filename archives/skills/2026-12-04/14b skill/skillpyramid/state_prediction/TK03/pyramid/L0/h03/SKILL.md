---
name: state-prediction-tk03-h03
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), A increases by +1 and B remains unchanged.  
  *Evidence:* Steps 3–6 of H03 (before: [7,5,10,6] → [11,5,10,6] after 4 V1 actions).  

- **V2 (B-C):** When B < C (LOW), B decreases by -1 and C increases by +1.  
  *Evidence:* Step 1 of H03 (before: [8,6,10,6] → [7,5,11,6] after V2).  

- **V3 (C-D):** When C > D (HIGH), C decreases by -1 and D remains unchanged.  
  *Evidence:* Steps 2 and 7 of H03 (before: [7,5,11,6] → [7,5,10,6] and [11,5,10,6] → [11,5,9,6] after V3).  

**Unresolved Cases:**  
- No evidence for V1 when A = B or A < B.  
- No evidence for V2 when B = C or B > C.  
- No evidence for V3 when C = D or C < D.  

**Applicability:**  
These rules apply to the observed comparison states in H03. Other possibilities (e.g., EQUAL cases) remain untested and cannot be ruled out.
