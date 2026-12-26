---
name: state-prediction-tk09-h20
description: |
  Skill: Valve Action Rules from Trajectory H20
---

### Skill: Valve Action Rules from Trajectory H20

**Established Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply delta `[-1, -1, +1, 0]` (Observed in steps 1 and 6).
   - **HIGH (C > D):** Apply delta `[0, 0, +1, 0]` (Observed in steps 2 and 7).

2. **V2 (B-C comparison):**
   - **LOW (B < C):** Apply delta `[0, 0, 0, +1]` (Observed in steps 3 and 5).

3. **V1 (A-B comparison):**
   - **HIGH (A > B):** Apply delta `[0, -1, +1, +1]` (Observed in steps 4 and 8).

**Unresolved Cases:**
- **V1:** No evidence for EQUAL (A = B) or LOW (A < B) cases.
- **V2:** No evidence for EQUAL (B = C) or HIGH (B > C) cases.
- **V3:** No evidence for LOW (C < D) case.

**Notes:**
- The observed rules align with the trajectory steps (e.g., step 1: V3 EQUAL → [-1, -1, +1, 0]; step 3: V2 LOW → [0, 0, 0, +1]).
- Unresolved cases (e.g., V1 EQUAL, V3 LOW) remain untested and require further data to confirm or refute.
