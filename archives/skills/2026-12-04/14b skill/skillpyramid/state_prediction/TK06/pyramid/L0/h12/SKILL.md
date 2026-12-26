---
name: state-prediction-tk06-h12
description: |
  Provisional Skill: Valve Action Patterns from Trajectory H12
---

### Provisional Skill: Valve Action Patterns from Trajectory H12

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **LOW (C < D):** Increases B by 1, decreases D by 1 (observed in step 1 of H12: [3,6,7,8] → [3,7,7,7]).
   - **EQUAL (C = D):** Increases A by 1 (observed in step 2 of H12: [3,7,7,7] → [4,7,7,7]).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** Increases A by 1 (observed in steps 3–4 of H12: [4,7,7,7] → [5,7,7,7] and [5,7,7,7] → [6,7,7,7]).

3. **V1 (A-B comparison):**
   - **LOW (A < B):** Decreases A by 1 (observed in step 5 of H12: [6,7,7,7] → [5,7,7,7]).

**Applicability:**
- These rules apply **only to the observed comparison cases** in H12. For example, V3’s HIGH (C > D) or V1’s HIGH/EQUAL cases are **untested** and cannot be inferred from this trajectory.

**Unresolved Cases:**
- No evidence exists for how V1 behaves in HIGH (A > B) or EQUAL (A = B) cases.
- No evidence exists for how V2 behaves in HIGH (B > C) or LOW (B < C) cases.
- V3’s HIGH case (C > D) is untested, as no step in H12 had C > D.

**Conclusion:**
The trajectory supports specific valve action patterns for **observed comparisons** but does not rule out alternative explanations for untested scenarios. Future tasks should verify these rules with additional data.
