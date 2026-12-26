---
name: state-prediction-tk02-h18
description: |
  Skill: Valve Action Effects from Trajectory H18
---

### Skill: Valve Action Effects from Trajectory H18

**Supported Rules:**
- **V1 (A-B comparison):**
  - **HIGH (A > B):** Decrease A by 1, decrease C by 1, increase D by 1 (observed in step 1 of H18: [4,3,2,7] → [3,3,1,8]).
  - **EQUAL (A = B):** Increase A by 1, decrease D by 1 (observed in step 2 of H18: [3,3,1,8] → [4,3,1,7]).
  - **LOW (A < B):** Increase A by 1 (observed in step 5 of H18: [2,3,0,7] → [3,3,0,7]).

- **V3 (C-D comparison):**
  - **LOW (C < D):** Decrease A by 1, decrease C by 1 (clamped to 0 if needed). Observed in step 3 of H18: [4,3,1,7] → [3,3,0,7], and step 6 of H18: [3,3,0,7] → [2,3,0,7].

- **V2 (B-C comparison):**
  - **HIGH (B > C):** No changes to any tank (observed in step 4 of H18: [2,3,0,7] → [2,3,0,7]).

**Unresolved Cases:**
- **V2:** No evidence for EQUAL (B = C) or LOW (B < C) cases.
- **V3:** No evidence for EQUAL (C = D) or HIGH (C > D) cases.

**Applicability:**  
The rules above are derived from the observed actions in trajectory H18. They apply to the specific comparison states encountered in that trajectory. Unresolved cases remain untested and require further evidence to confirm or refute. For example, opening V2 when B = C or B < C might produce different effects not yet observed. Similarly, V3's behavior in EQUAL or HIGH comparisons is unknown.
