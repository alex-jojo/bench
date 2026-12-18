---
name: state-prediction-tk09-h01
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - *EQUAL (A = B):* Delta vector `[-0, 0, -1, 0]` (reduces C by 1, others unchanged).
- **V2 (B and C):**
  - *EQUAL (B = C):* Delta vector `[-1, 0, +1, 0]` (reduces A by 1, increases C by 1).
  - *LOW (B < C):* Delta vector `[0, 0, 0, +1]` (increases D by 1).
- **V3 (C and D):**
  - *LOW (C < D):* Delta vector `[-1, 0, 0, +1]` (reduces A by 1, increases D by 1).

**Observations:**
- The trajectory confirms these deltas for the tested cases. For example:
  - **V2 (EQUAL)** in step 1: A decreased by 1, C increased by 1 (matches `[-1, 0, +1, 0]`).
  - **V3 (LOW)** in step 2: A decreased by 1, D increased by 1 (matches `[-1, 0, 0, +1]`).
  - **V1 (EQUAL)** in step 5: C decreased by 1 (matches `[0, 0, -1, 0]`).

**Unresolved Cases:**
- **V2 (HIGH):** No data exists for B > C. Could involve other deltas (e.g., increasing B or decreasing C).
- **V3 (HIGH):** No data for C > D. Could involve other deltas (e.g., increasing C or decreasing D).
- **V1 (HIGH/LOW):** No data for A > B or A < B. Deltas for these cases remain untested.

**Note:** The rules apply only to the observed comparison cases. Other scenarios (e.g., HIGH) are not validated and require further experimentation.
