---
name: state-prediction-q07-h18
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

- **K1 (inspects B):**
  - **SPLIT** (B cards in positions 3 and 5): Swap positions 3 and 6.
  - **BOTH_RIGHT** (B cards in positions 4 and 6): Swap positions 2 and 4.

- **K3 (inspects G):**
  - **SPLIT** (G cards in positions 1 and 4): Swap positions 3 and 6.
  - **BOTH_LEFT** (G cards in positions 1 and 2): Rotate left by 1 (new order: [2,3,4,5,6,1]).

- **K2 (inspects R):**
  - **BOTH_RIGHT** (R cards in positions 4 and 5): Swap positions 3 and 4.

**Unresolved Cases:**
- K1 with **BOTH_LEFT** (e.g., B cards in positions 1-3).
- K2 with **BOTH_LEFT** or **SPLIT** (e.g., R cards in positions 1-3 or split across halves).
- K3 with **BOTH_RIGHT** (e.g., G cards in positions 4-6).

**Observations from Trajectory H18:**
- K1's **SPLIT** rule swaps positions 3 ↔ 6 (step 2).
- K1's **BOTH_RIGHT** rule swaps positions 2 ↔ 4 (step 3).
- K3's **SPLIT** rule swaps positions 3 ↔ 6 (step 1).
- K3's **BOTH_LEFT** rule rotates left by 1 (step 5).
- K2's **BOTH_RIGHT** rule swaps positions 3 ↔ 4 (step 4).

**Note:** These rules are derived from observed transitions in H18. Other branches (e.g., K2 with SPLIT, K1 with BOTH_LEFT) remain untested and cannot be generalized from this trajectory alone.
