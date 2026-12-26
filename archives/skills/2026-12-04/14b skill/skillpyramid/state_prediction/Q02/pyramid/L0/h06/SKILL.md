---
name: state-prediction-q02-h06
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Observed Rules:**
- **K1 (B):**
  - **SPLIT (B cards in positions 1-3 and 4-6):** Swaps the left half with the right half, but only partially. In trajectory H06, pressing K1 when B cards were split (positions 3 and 5) resulted in the first three elements `[G7, R83, B12]` becoming `[G37, G7, R83]` (original right half's first element `G37` moved to position 1, and left half's first two elements shifted).
  - **BOTH_RIGHT (B cards in positions 4-6):** Moves the B cards to the left half. In H06, pressing K1 when B cards were in positions 4 and 5 caused them to move to positions 3 and 4.
- **K2 (G):**
  - **BOTH_LEFT (G cards in positions 1-3):** Moves the G cards to the right half. In H06, pressing K2 when G cards were in positions 1 and 2 caused them to shift to positions 6 and 4, respectively.
- **K3 (R):**
  - **BOTH_RIGHT (R cards in positions 4-6):** Swaps the first element of the left half with the first element of the right half. In H06, pressing K3 when R cards were in positions 4 and 5 caused `R16` (position 4) to move to position 1.
  - **BOTH_LEFT (R cards in positions 1-3):** Swaps the first and third elements of the left half. In H06, pressing K3 when R cards were in positions 1 and 2 caused `R16` (position 1) to move to position 2 and `B21` (position 3) to move to position 1.

**Unresolved Cases:**
- The exact rearrangement rules for **K1 (B)** when both cards are in the **BOTH_LEFT** case are untested in this trajectory.
- The full effect of **K2 (G)** when cards are **SPLIT** is untested.
- **K3 (R)** when cards are **SPLIT** is untested.

**Applicability:**
- These rules apply to the observed cases in trajectory H06. Other scenarios (e.g., SPLIT for K2 or K3) require further testing.
