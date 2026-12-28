---
name: state-prediction-tk07-h04
description: |
  Supported Rules:
---

The skill identifies the valve rules based on the trajectory's observed changes. Here's the breakdown:

### Supported Rules:
1. **V1 (A/B):**
   - **HIGH (A > B):** `[0, -1, 0, 0]` (B decreases by 1).
   - **EQUAL (A = B):** `[0, 0, 0, 0]` (no change).
   - **LOW (A < B):** `[0, +1, 0, 0]` (B increases by 1).

2. **V2 (B/C):**
   - **LOW (B < C):** `[-1, +1, -1, 0]` (A decreases by 1, B +1, C -1).
   - **EQUAL (B = C):** `[0, 0, 0, 0]` (no change).
   - **HIGH (B > C):** `[0, +1, -1, 0]` (B +1, C -1).

3. **V3 (C/D):**
   - **HIGH (C > D):** `[+1, 0, +1, 0]` (A +1, C +1).
   - **EQUAL (C = D):** `[0, 0, 0, 0]` (no change).
   - **LOW (C < D):** `[0, 0, -1, 0]` (C -1).

### Applicability:
- **V1** is applied when A and B are compared.
- **V2** is applied when B and C are compared.
- **V3** is applied when C and D are compared.

### Unresolved Cases:
- The **V2** rule for **LOW** (step 2) causes **A** to decrease, which contradicts the problem's assertion that only B/C are affected. This suggests a possible inconsistency in the example or a misinterpretation of the delta vector application.
- **V3**'s **HIGH** rule (step 4) affects **A**, which is not part of its assigned tanks (C/D), indicating a potential error in the example or an exception to the problem's constraints.

### Evidence:
- **Trajectory H04** confirms the rules for V1, V2 (LOW), and V3 (HIGH). The delta vectors are derived from the observed after states.  
- **Unverified possibilities** remain for V2 (HIGH) and V3 (LOW), as the example does not provide sufficient data to confirm these cases.  

This skill reflects the observed patterns but acknowledges unresolved discrepancies in the example.
