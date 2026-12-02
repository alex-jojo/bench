---
name: state-prediction-q01-h09
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Observed Rules:**

1. **K1 (R)**:
   - **BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K1 moves the rightmost red card to the end of the queue (e.g., step 2: R38 moved from position 5 to 6).
   - **SPLIT**: When red cards are split across halves, pressing K1 swaps their positions between halves (e.g., step 7: R38 moved from position 4 to 1, R14 from 3 to 4).

2. **K2 (B)**:
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K2 moves the rightmost blue card to the end (e.g., step 4: B68 moved from position 3 to 6).
   - **SPLIT**: When blue cards are split, pressing K2 swaps their positions (e.g., step 5: B68 moved from 6 to 2, B22 from 2 to 6).

3. **K3 (G)**:
   - **BOTH_LEFT**: When both green cards are in positions 1–3, pressing K3 moves the leftmost green card to the end (e.g., step 6: G14 moved from position 1 to 6).
   - **SPLIT**: When green cards are split, pressing K3 moves the rightmost green card to the end (e.g., step 1: G13 moved from position 5 to 6).

**Unresolved Cases**:
- The rule for K1 when both red cards are in the **left half** (positions 1–3) is untested in this trajectory.
- The exact behavior of K3 when both green cards are in the **right half** (positions 4–6) is untested.

**Applicability**:
- The above rules apply to the observed cases in trajectory H09. They are derived from the transitions that led to the goal state. Unobserved cases (e.g., K1 with both red cards in the left half) remain unresolved and require further testing.
