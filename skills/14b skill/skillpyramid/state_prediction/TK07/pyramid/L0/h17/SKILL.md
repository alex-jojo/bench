---
name: state-prediction-tk07-h17
description: |
  Skill: Valve Action Rules from Trajectory H17
---

### Skill: Valve Action Rules from Trajectory H17

**Supported Rules:**
- **V3 (C-D Valve):**
  - **EQUAL (C=D):** `[0, +1, +1, 0]` (e.g., step 1: B and C increase, A and D unchanged).
  - **HIGH (C>D):** `[1, -1, +1, 0]` (e.g., steps 2 and 4: A increases, B decreases, C increases, D unchanged).
- **V2 (B-C Valve):**
  - **HIGH (B>C):** `[0, 0, -1, 0]` (e.g., step 3: C decreases, others unchanged).
- **V1 (A-B Valve):**
  - **HIGH (A>B):** `[0, -1, +1, 0]` (e.g., step 5: B decreases, C increases, others unchanged).

**Applicability:**
- These rules apply when the specified valve's assigned tanks match the observed comparison (HIGH, EQUAL, or LOW) in the `before` state.
- Changes are applied simultaneously across all four tanks, with levels clamped to ≥0.

**Unresolved Cases:**
- **Untested Possibilities:** 
  - V3 with **LOW (C<D)** or **EQUAL** (if other scenarios exist).
  - V2 with **LOW (B<C)** or **EQUAL**.
  - V1 with **LOW (A<B)** or **EQUAL**.
- **No evidence** rules out these cases, but they remain unconfirmed due to lack of trajectory data.

**Observations from H17:**
- The trajectory consistently applied the above rules, but failed to reach the goal `[12,6,10,5]` within the budget. For example, step 5 (V1 action) increased C to 8, but B dropped to 7, diverging from the goal’s B=6. This suggests the rules are valid but insufficient for the goal under the given constraints.
