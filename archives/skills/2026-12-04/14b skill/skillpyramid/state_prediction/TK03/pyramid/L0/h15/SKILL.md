---
name: state-prediction-tk03-h15
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), opening V1 increases A by 1, leaves B unchanged.  
  *Evidence:* Steps 2–5 (trajectory H15), where A increased from 9→13 while B remained 8.
- **V2 (B-C):** When B < C (LOW), opening V2 decreases B by 1, increases C by 1.  
  *Evidence:* Step 6 (trajectory H15), B dropped from 8→7, C rose from 9→10.
- **V3 (C-D):** When C > D (HIGH), opening V3 decreases C by 1, leaves D unchanged.  
  *Evidence:* Steps 1 and 8 (trajectory H15), C dropped from 10→9 and 10→9, D remained 7.

**Untested Possibilities:**  
- V1 behavior when A = B or A < B.  
- V2 behavior when B = C or B > C.  
- V3 behavior when C = D or C < D.  

**Applicability:**  
These rules apply to the observed comparison states in trajectory H15. Other scenarios remain unresolved and require further testing.
