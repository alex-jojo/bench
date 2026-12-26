---
name: state-prediction-tk01-h07
description: |
  Skill: Valve Action Effects from Trajectory H07
---

### Skill: Valve Action Effects from Trajectory H07

**Established Rules:**
1. **V1 (A-B)**:
   - **EQUAL (A = B)**: `[0, +1, 0, 0]` (e.g., step 2: B increases by 1).
   - **LOW (A < B)**: `[-1, +1, 0, 0]` (e.g., steps 4 and 6: A decreases by 1, B increases by 1).

2. **V2 (B-C)**:
   - **EQUAL (B = C)**: `[0, 0, +1, 0]` (e.g., steps 1 and 3: C increases by 1).

3. **V3 (C-D)**:
   - **HIGH (C > D)**: `[+1, 0, +1, 0]` (e.g., step 5: A and C increase by 1).

**Unresolved Cases:**
- **V1 (A-B)** in **HIGH (A > B)**: No observed data.
- **V2 (B-C)** in **HIGH (B > C)** or **LOW (B < C)**: No observed data.
- **V3 (C-D)** in **EQUAL (C = D)** or **LOW (C < D)**: No observed data.

**Observations from H07**:
- The trajectory confirms the effects of V1 (EQUAL/LOW), V2 (EQUAL), and V3 (HIGH) but does not test other comparison cases for these valves.
- The failure to reach the goal (`reward: 0`) does not invalidate the inferred rules, as individual steps were executed correctly.
