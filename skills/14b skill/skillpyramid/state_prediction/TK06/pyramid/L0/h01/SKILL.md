---
name: state-prediction-tk06-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V2 (B-C comparison):**
  - **EQUAL (B = C):** Increases **A** by 1 (observed in step 1, trajectory H01).
  - **HIGH (B > C):** Increases **C** by 1 and decreases **D** by 1 (observed in step 4, H01).
- **V3 (C-D comparison):**
  - **HIGH (C > D):** Increases **B** by 1, decreases **C** by 1, increases **D** by 1 (observed in step 2, H01).
  - **LOW (C < D):** Increases **B** by 1 and decreases **D** by 1 (observed in step 3, H01).
- **V1 (A-B comparison):**
  - **HIGH (A > B):** Increases **A** by 1, decreases **C** by 1, increases **D** by 1 (observed in step 5, H01).

**Applicability:**
These rules apply when the specified valve is opened **once** and the connected tanks are in the observed comparison state (HIGH, EQUAL, LOW). The changes are simultaneous across all tanks.

**Unresolved Cases:**
- **V2 (B-C):** No evidence for **LOW (B < C)** scenarios.
- **V3 (C-D):** No evidence for **EQUAL (C = D)** scenarios.
- **V1 (A-B):** No evidence for **EQUAL (A = B)** or **LOW (A < B)** scenarios.

**Trajectory Evidence:**
- Trajectory **H01** confirms the above rules for the tested conditions. Other possibilities remain untested and require further observation.
