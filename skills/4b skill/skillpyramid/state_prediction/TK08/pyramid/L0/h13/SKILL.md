---
name: state-prediction-tk08-h13
description: |
  The supported rules for the instance are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks based on the comparison case between its controlled tanks.
---

The supported rules for the instance are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks based on the comparison case between its controlled tanks. 

**Rules:**
- **V1 (A/B):**
  - **LOW (A < B):** Delta `[0, -1, 0, +1]` (A unchanged, B decreases by 1, D increases by 1).
  - **EQUAL (A = B):** Delta `[+1, -1, -1, 0]` (A increases by 1, B decreases by 1, C decreases by 1).
- **V2 (B/C):**
  - **EQUAL (B = C):** Delta `[-1, -1, 0, 0]` (A and B decrease by 1).
  - **LOW (B < C):** Delta `[0, 0, 0, 0]` (no change).
- **V3 (C/D):**
  - **EQUAL (C = D):** Delta `[+1, 0, 0, 0]` (A increases by 1).

**Unresolved Cases:**
- **V1** in **HIGH (A > B)**: No data in the trajectory.
- **V2** in **HIGH (B > C)**: No data.
- **V3** in **HIGH (C > D)**: No data.
- **V2** in **EQUAL** (step 5) has a delta of `[0, 0, 0, 0]`, which contradicts the earlier rule for EQUAL (step 1), but this is an exception not covered by the given data.

**Evidence:**
- Trajectory ID: **H13**. Steps 1–6 validate the rules for V1 (LOW/EQUAL), V2 (EQUAL/LOW), and V3 (EQUAL). The discrepancy in V2's EQUAL case (step 5) suggests an exception not captured by the rules. 

**Conclusion:** The rules are supported by the trajectory's steps, but other comparison cases remain untested and require further evidence.
