---
name: state-prediction-q07-h19
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Observed Rules:**
- **K3 (G):**
  - **SPLIT (one G in left half, one in right):** Moves the right G to position 3, swapping with the card in position 3 (e.g., H19 Step 1: G28 moves from 6→3, B61 from 3→6).
  - **BOTH_LEFT (both G in positions 1–3):** Swaps the two G cards and moves the second G to position 6 (H19 Step 3: G80 from 1→6, G28 from 2→1).
  - **BOTH_RIGHT (both G in positions 4–6):** Swaps the two G cards with the card in position 4 (H19 Step 5: G28 and G80 move to 4–5, B61 from 4→6).

- **K2 (R):**
  - **BOTH_RIGHT (both R in positions 4–6):** Moves R cards to positions 3–4, swapping with cards in positions 2–3 (H19 Step 2: R82 and R37 move to 3–4, G80 from 1→2).
  - **BOTH_LEFT (both R in positions 1–3):** Swaps positions 1 and 5 (H19 Step 4: B51 from 5→1, G28 from 1→5).

**Applicability:**
- These rules apply when the branch (SPLIT, BOTH_LEFT, BOTH_RIGHT) matches the positions of the inspected color's cards. Use the corresponding rule for the key and branch observed in the current state.

**Unresolved Cases:**
- No evidence yet for **K1 (B)**'s rules. The trajectory does not include K1 actions, so its behavior remains untested.

**Trajectory Evidence:**
- H19 Steps 1–5 confirm the above rules for K2 and K3. The final state matches the goal, validating the rules' correctness in this case.
