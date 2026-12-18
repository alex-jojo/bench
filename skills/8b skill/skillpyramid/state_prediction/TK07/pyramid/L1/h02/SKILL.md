---
name: state-prediction-tk07-h02
description: |
  Skill: Valve Rule Inference from Trajectory H02 with Delta Application Reuse
---

### Skill: Valve Rule Inference from Trajectory H02

**Rules Derived:**

1. **Valve V1 (A & B):**
   - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1)
   - **EQUAL (A = B):** `[+1, +1, 0, 0]` (A and B increase by 1)
   - **HIGH (A > B):** Unobserved; likely `[0, 0, 0, 0]` (no change)

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** `[0, 0, -1, 0]` (C decreases by 1)
   - **EQUAL (B = C):** Unobserved
   - **LOW (B < C):** Unobserved

3. **Valve V3 (C & D):**
   - **EQUAL (C = D):** `[0, +1, +1, 0]` (B and C increase by 1)
   - **HIGH (C > D):** `[0, 0, +1, 0]` (C increases by 1)
   - **LOW (C < D):** Unobserved

**Observations:**
- **Step 1 (V3, EQUAL):** C increases by 1 (from 3 → 4), D remains same (3 → 3). B increases by 1 (8 → 9), which contradicts V3's expected effect on C/D. This suggests a possible error in the example or an unobserved rule.
- **Step 2 (V2, HIGH):** C decreases by 1 (4 → 3), B remains same (9 → 9). Consistent with V2's rule.
- **Step 3 (V1, LOW):** B decreases by 1 (9 → 8), A remains same (8 → 8). Consistent with V1's rule.
- **Step 4 (V1, EQUAL):** A and B increase by 1 (8 → 9). Consistent with V1's rule.
- **Step 6 (V3, HIGH):** C increases by 1 (3 → 4), D remains same (1 → 1). Consistent with V3's rule.

**Unresolved Cases:**
- The rule for **V3 when C = D** involves B increasing, which is not part of V3's assigned tanks (C/D). This may indicate an error in the example or an untested rule.
- **V1's HIGH case** and **V2's EQUAL/LOW cases** are unobserved, requiring further testing.

**Conclusion:**
The trajectory supports rules for V1 and V2, but V3's EQUAL case shows an inconsistency. The skill assumes the derived rules apply, while noting the ambiguity in V3's EQUAL case.

[reuse skill: valve-delta-application | when: delta vector selected | provides: tank level updates]
