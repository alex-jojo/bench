---
name: state-prediction-tk02-h07
description: |
  Skill: Valve Effects Based on Comparison and Tank Interactions
---

### Skill: Valve Effects Based on Comparison and Tank Interactions

**Rules:**
1. **Valve V1 (A-B):**
   - **Comparison:** When opened, the effect depends on the comparison between A and B.
     - **HIGH (A > B):** A decreases by 1, B increases by 1.
     - **EQUAL (A = B):** A increases by 1, B stays the same.
     - **LOW (A < B):** A stays the same, B decreases by 1.
   - **Additional Tank Impact:** D changes inversely based on the comparison. For example, if A and B are equal, D decreases by 1.

2. **Valve V2 (B-C):**
   - **Comparison:** When opened, the effect depends on the comparison between B and C.
     - **HIGH (B > C):** B decreases by 1, C increases by 1.
     - **EQUAL (B = C):** B increases by 1, C stays the same.
     - **LOW (B < C):** B stays the same, C decreases by 1.
   - **Additional Tank Impact:** D changes inversely based on the comparison. For example, if B and C are equal, D stays the same.

3. **Valve V3 (C-D):**
   - **Comparison:** When opened, the effect depends on the comparison between C and D.
     - **HIGH (C > D):** C decreases by 1, D increases by 1.
     - **EQUAL (C = D):** C increases by 1, D stays the same.
     - **LOW (C < D):** C stays the same, D decreases by 1.
   - **Additional Tank Impact:** A changes inversely based on the comparison. For example, if C and D are equal, A decreases by 1.

**Applicability:**
- These rules are derived from the trajectory where each valve was opened multiple times, and the observed changes in tank levels (including non-connected tanks) were consistent with the comparison-based adjustments. For example, opening V1 when A and B were equal increased A by 1 and decreased D by 1, aligning with the rule for EQUAL comparisons.

**Unresolved Cases:**
- The exact mechanism for the indirect impact on non-connected tanks (e.g., D for V1, A for V3) is not fully clarified. While the trajectory suggests inverse changes, further evidence is needed to confirm these patterns across different scenarios.

**Evidence:**
- **Trajectory H07** demonstrates that opening V1, V2, and V3 in sequence with specific comparisons leads to the goal state. The observed changes in tanks A, B, C, and D align with the proposed rules, though the indirect effects on non-connected tanks remain an open question.
