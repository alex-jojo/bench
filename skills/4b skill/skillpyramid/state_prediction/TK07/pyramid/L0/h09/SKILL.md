---
name: state-prediction-tk07-h09
description: |
  Supported Rules:
---

The skill derived from the trajectory **H09** establishes the following rules based on observed valve behaviors:

### Supported Rules:
1. **Valve V2 (B and C):**
   - **Comparison Case: EQUAL (B = C):** Delta vector `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).
   - **Comparison Case: LOW (B < C):** Delta vector `[-1, +1, -1, 0]` (A decreases by 1, B increases by 1, C decreases by 1).

2. **Valve V1 (A and B):**
   - **Comparison Case: HIGH (A > B):** Delta vector `[0, 0, 0, 0]` (no changes).

3. **Valve V3 (C and D):**
   - **Comparison Case: LOW (C < D):** Delta vector `[0, 0, 0, 0]` (no changes).

### Unresolved Cases:
- **Valve V2 (B > C):** No observed steps for this case.
- **Valve V1 (A = B or A < B):** No observed steps for these cases.
- **Valve V3 (C > D or C = D):** No observed steps for these cases.

### Observations:
- **Step 1 (V2, EQUAL):** Delta applied as `[-1, 0, 0, +1]`.
- **Step 8 (V2, LOW):** Delta applied as `[-1, +1, -1, 0]`.
- **Step 3 (V1, HIGH):** Delta applied as `[0, 0, 0, 0]`.
- **Steps 4, 6, 7 (V3, LOW):** Delta applied as `[0, 0, 0, 0]`.

### Notes:
- The delta vectors are applied simultaneously to all four tanks, even though valves are assigned to two tanks. This implies that the delta vector may affect non-target tanks in some cases (e.g., V2 with EQUAL case).
- Unresolved cases cannot be determined from the provided trajectory, as no steps occurred for these scenarios.
