---
name: state-prediction-tk04-h19
description: |
  **Skill Output:**
---

**Skill Output:**

The trajectory H19 establishes the following rules for valve effects based on comparison cases:

1. **V1 (A/B):**
   - **LOW (A < B):** Delta [0, +1, 0, 0] (B increases by 1).
   - **EQUAL (A = B):** Delta [0, 0, 0, 0] (no change).
   - **HIGH (A > B):** Delta [0, -1, 0, 0] (B decreases by 1).

2. **V2 (B/C):**
   - **LOW (B < C):** Delta [0, 0, 0, +1] (D increases by 1).
   - **EQUAL (B = C):** Delta [0, 0, 0, 0] (no change).
   - **HIGH (B > C):** Delta [0, 0, 0, -1] (D decreases by 1).

3. **V3 (C/D):**
   - **LOW (C < D):** Delta [0, 0, 0, +1] (D increases by 1).
   - **EQUAL (C = D):** Delta [0, 0, 0, +1] (D increases by 1).
   - **HIGH (C > D):** Delta [0, 0, 0, -1] (D decreases by 1).

**Applicability:**
- **V1** rules are confirmed by step 2 (LOW case).
- **V2** rules are confirmed by steps 1, 3, and 4 (LOW case).
- **V3** rules are confirmed by step 6 (EQUAL case).

**Unresolved Cases:**
- **V1 HIGH (A > B):** Not tested in the trajectory.
- **V2 HIGH (B > C):** Not tested in the trajectory.
- **V3 HIGH (C > D):** Not tested in the trajectory.

**Notes:**
- The delta vectors apply to all four tanks, even though valves are assigned to two tanks. This is inferred from the trajectory data.
- The EQUAL case for V3 (C = D) results in D increasing by 1, which may not align with the valve's assigned tanks (C/D), but is supported by the trajectory.
