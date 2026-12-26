---
name: state-prediction-q01-h19
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_RIGHT**: When both red cards are in positions 4–6, move the leftmost red (position 4) to the end (position 6), and the other red (position 6) shifts left to position 5. The card originally in position 5 moves to position 4. (Observed in H19 step 1).
  - **SPLIT**: When red cards are split (one in positions 1–3, one in 4–6), move the rightmost red to the front (position 1) and the leftmost red to position 4. (Observed in H19 step 5).

- **K3 (Green):**
  - **BOTH_LEFT**: When both green cards are in positions 1–3, move the first green (position 1) to the end (position 6) and the second green (position 2) to the front (position 1). (Observed in H19 step 2).
  - **SPLIT**: When green cards are split, swap the green card in the right half (positions 4–6) with the card in the same position that is not green. (Observed in H19 step 4).

- **K2 (Blue):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, move the rightmost blue (position 3) to the end (position 6). (Observed in H19 step 3).
  - **SPLIT**: When blue cards are split, swap the two blue cards. (Observed in H19 step 6).

**Applicability:**
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key. The trajectory H19 provides direct evidence for these actions.

**Unresolved Cases:**
- The rule for **K1 (Red)** in the **BOTH_RIGHT** case is inferred from a single step (H19 step 1). Further examples are needed to confirm consistency.
- No evidence exists for **K1 (Red)** in the **BOTH_LEFT** case or **K3 (Green)** in the **BOTH_RIGHT** case. These remain untested.

**Cited Trajectory:** H19.
