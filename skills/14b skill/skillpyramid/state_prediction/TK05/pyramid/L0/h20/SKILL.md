---
name: state-prediction-tk05-h20
description: |
  Skill: Valve Behavior Based on Tank Comparisons
---

### Skill: Valve Behavior Based on Tank Comparisons

**Supported Rules:**
- **V3 (C-D):**
  - **EQUAL:** D increases by 1 (observed in trajectory H20 step 1).
  - **LOW (C < D):** B decreases by 1, C increases by 1, D increases by 1 (observed in H20 steps 2 and 8).
  - **HIGH (C > D):** B decreases by 1, D decreases by 1 (observed in H20 step 6).
- **V2 (B-C):**
  - **LOW (B < C):** A increases by 1, C increases by 1 (observed in H20 steps 3–5).
- **V1 (A-B):**
  - **EQUAL:** A decreases by 1 (observed in H20 step 7).

**Applicability:**
- Rules apply when the valve is opened **exactly once** and the comparison (HIGH, EQUAL, LOW) between the assigned tanks matches the observed case. Changes to non-connected tanks (e.g., B during V3) are inferred from trajectory data.

**Unresolved Cases:**
- **V1:** No observations for HIGH (A > B) or LOW (A < B) comparisons.
- **V2:** No observations for EQUAL (B = C) or HIGH (B > C) comparisons.
- **V3:** No observations for cases where changes to A or B occur beyond the established patterns (e.g., C > D with A or B changes).

**Evidence:**
- Trajectory H20 confirms the above rules for V3 (steps 1, 2, 6, 8), V2 (steps 3–5), and V1 (step 7). Other possibilities (e.g., V1 HIGH) remain untested.
