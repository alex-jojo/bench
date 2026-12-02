---
name: state-prediction-tk06-h09
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

- **Valve V1 (A and B):**
  - **LOW (A < B):** A decreases by 1, B remains unchanged.
  - **HIGH (A > B):** B increases by 1, A remains unchanged.
  - **EQUAL:** No change.

- **Valve V2 (B and C):**
  - **HIGH (B > C):** C increases by 1, B remains unchanged.
  - **LOW (B < C):** B increases by 1, C remains unchanged.
  - **EQUAL:** No change.

- **Valve V3 (C and D):**
  - **LOW (C < D):** D decreases by 1, C remains unchanged.
  - **HIGH (C > D):** C decreases by 1, D increases by 1.
  - **EQUAL:** No change.

**Applicability:**
- These rules are derived from the observed trajectory steps where the valve's effect was consistent with the comparison cases. For example:
  - **V2 in HIGH (B > C):** Steps 1–5 show C increases by 1.
  - **V3 in HIGH (C > D):** Step 6 shows C decreases by 1 and D increases by 1.
  - **V1 in LOW (A < B):** Step 8 shows A decreases by 1.

**Unresolved Cases:**
- **Valve V2 in HIGH (B > C):** Step 7 contradicts the pattern (B increases by 1 instead of C). This could be due to an error in the trajectory, a missing rule, or an edge case (e.g., tank levels reaching a limit). However, the majority of steps support the rule that C increases by 1 in HIGH cases.

**Citations:**
- **Trajectory ID H09** provides evidence for all rules, with step 7 being an outlier for V2.
