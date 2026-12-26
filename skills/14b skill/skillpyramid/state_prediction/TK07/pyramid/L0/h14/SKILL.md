---
name: state-prediction-tk07-h14
description: |
  Skill: Valve Action Effects from Trajectory H14
---

### Skill: Valve Action Effects from Trajectory H14

**Supported Rules:**
- **V2 (B-C comparison):**
  - **LOW (B < C):** A decreases by 1, B increases by 1, C decreases by 1, D unchanged.  
    *Observed in steps 1, 5.*
  - **EQUAL (B = C):** A decreases by 1, D increases by 1.  
    *Observed in steps 2, 6.*

- **V3 (C-D comparison):**
  - **LOW (C < D):** B decreases by 1.  
    *Observed in steps 3, 4, 7.*

**Unresolved Cases:**
- **V1 (A-B comparison):** No actions or observations involving V1 in this trajectory.
- **V2 (HIGH, C < B):** Not tested; no instances where B > C.
- **V3 (EQUAL, C = D) or HIGH (C > D):** Not tested; only observed LOW case for V3.

**Evidence:**
- Trajectory H14 confirms the above rules for V2 (LOW/EQUAL) and V3 (LOW).  
- Other scenarios (e.g., V1, V2 HIGH, V3 EQUAL/HIGH) remain untested and cannot be inferred from this data.
