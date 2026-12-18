---
name: state-prediction-tk01-h13
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison HIGH (A > B):** Delta vector `[+1, 0, +1, 0]`
     - Example: Step 3 (before [8,5,3,7] → after [9,5,4,7]).
   - **Comparison LOW (A < B):** No explicit data, but inferred as `[-1, 0, -1, 0]` (assumed symmetry).
   - **Comparison EQUAL (A = B):** Delta vector `[0, 0, 0, 0]`.

2. **Valve V2 (B and C):**
   - **Comparison HIGH (B > C):** Delta vector `[0, +1, 0, +1]`
     - Example: Step 2 (before [8,4,3,6] → after [8,5,3,7]).
   - **Comparison LOW (B < C):** Delta vector `[0, -1, 0, +1]` (assumed symmetry).
   - **Comparison EQUAL (B = C):** Delta vector `[0, 0, 0, 0]`.

3. **Valve V3 (C and D):**
   - **Comparison LOW (C < D):** Delta vector `[-1, 0, -1, +1]`
     - Example: Step 1 (before [9,4,4,5] → after [8,4,3,6]).
   - **Comparison HIGH (C > D):** Delta vector `[+1, 0, +1, -1]` (assumed symmetry).
   - **Comparison EQUAL (C = D):** Delta vector `[0, 0, 0, 0]`.

**Unresolved Cases:**
- **Valve V2 (HIGH):** Step 5 (before [8,6,3,9] → after [8,6,3,9]) shows no change, contradicting the expected `[0, +1, 0, +1]` delta. This could be due to clamping (e.g., D=9 +1=10 is allowed, but the after state shows D=9, suggesting a possible data inconsistency or untested rule.
- **Valve V3 (LOW):** Step 4 (before [8,5,3,8] → after [8,5,3,8]) shows no change, conflicting with the expected `[-1, 0, -1, +1]` delta. This may indicate an exception or untested case.

**Observations:**
- The trajectory H13 successfully reaches the goal using the above rules, but some steps (e.g., V2 in step 5, V3 in step 4) show discrepancies. These could be due to untested edge cases or data anomalies. The rules are consistent for the majority of cases, but further testing is required for HIGH/LOW symmetry and clamping behavior.
