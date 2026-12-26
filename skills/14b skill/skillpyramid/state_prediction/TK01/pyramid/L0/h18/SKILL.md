---
name: state-prediction-tk01-h18
description: |
  Skill: Valve Action Rules from Trajectory H18
---

### Skill: Valve Action Rules from Trajectory H18

**Supported Rules:**
- **V1 (A-B):** When **A > B (HIGH)**, increases **A by +1**.  
  *Evidence:* Steps 5 and 6 (before [6,4,10,0] → after [7,4,11,0] and [8,4,12,0]).

- **V2 (B-C):** When **B ≤ C (EQUAL or LOW)**, increases **C by +1**.  
  *Evidence:* Steps 1 (B=6=C=6), 3 (B=5 < C=9), and 4 (B=4 < C=10).

- **V3 (C-D):** When **C > D (HIGH)**, increases **A by +1 and C by +1**.  
  *Evidence:* Step 2 (C=7 > D=2 → after [6,6,8,2]).

**Unresolved Cases:**
- **V2 (B-C):** No observed behavior when **B > C (HIGH)**.  
- **V3 (C-D):** No observed behavior when **C ≤ D (EQUAL or LOW)**.  

**Applicability:**  
The rules apply to the observed comparison cases in H18. Untested scenarios (e.g., V2 on B > C, V3 on C ≤ D) remain unconfirmed and may require further data.
