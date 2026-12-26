---
name: state-prediction-tk06-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V1 (A-B)**:
   - **LOW (A < B)**: Apply delta `[-1, 0, 0, 0]` (e.g., steps 2, 5, 6).
2. **V2 (B-C)**:
   - **HIGH (B > C)**: Apply delta `[0, 0, +1, -1]` (e.g., step 3).
3. **V3 (C-D)**:
   - **HIGH (C > D)**: Apply delta `[0, +1, -1, +1]` (e.g., steps 1, 4).
   - **EQUAL (C = D)**: Apply delta `[1, 0, 0, 0]` (e.g., step 7).

**Unresolved Cases:**
- **V1**: No evidence for EQUAL (A=B) or HIGH (A > B) cases.
- **V2**: No evidence for EQUAL (B=C) or LOW (B < C) cases.
- **V3**: No evidence for LOW (C < D) case.

**Observations from H19:**
- Opening valves applies predefined delta vectors for their assigned tanks, even if unrelated tanks change (e.g., V3 affects B in HIGH case).
- Zero values are enforced if negative (e.g., step 7: A=3→4 via V3 EQUAL case).

**Untested Possibilities:**
- Other comparison cases (e.g., V1 HIGH, V2 LOW) are not confirmed by this trajectory.
