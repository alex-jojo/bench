---
name: state-prediction-q06-h12
description: |
  Skill: Rearrangement Rules for Key Presses
---

### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**
- **K1 (G):**
  - **both_left**: Swap the two G cards in positions 1-3.
  - **both_right**: Swap the two G cards in positions 4-6.
  - **split**: Move the right G card to position 6, and the card at position 6 to position 4 (e.g., in trajectory H12, G10 moved from 4→6, R1 from 6→4).
- **K3 (R):**
  - **both_right**: Swap the two R cards in positions 4-6 (e.g., in trajectory H12, R69 and R1 swapped in positions 4→6 and 6→4).
  - **split**: Move the left R card to position 4, and the right R card to position 5 (e.g., in trajectory H12, R69 moved from 3→4, R1 from 6→5).
- **K2 (B):**
  - **split**: Move the left B card to position 2, and the right B card to position 3 (e.g., in trajectory H12, B84 moved from 3→2, B10 from 4→3).

**Unresolved Cases:**
- **K2**: Behavior for **both_left** (both B cards in positions 1-3) or **both_right** (both B cards in positions 4-6) is not observed in the trajectory.
- **K1**: No explicit example for **both_left** (though the split case is validated).
- **K3**: No explicit example for **both_left** (though the split and both_right cases are validated).

**Evidence from Trajectory H12:**
- The split case for K1, K3, and K2 is directly observed, confirming their respective rules.
- The both_right case for K3 is validated through swapping.
- The terminal reward of 0 indicates the goal state was not reached within the budget, but intermediate steps provide actionable rules for key presses.
