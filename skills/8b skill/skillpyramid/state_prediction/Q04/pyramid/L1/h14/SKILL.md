---
name: state-prediction-q04-h14
description: |
  Skill: Color-Specific Rearrangement Rules Based on Positional Cases
---

### Skill: Color-Specific Rearrangement Rules Based on Positional Cases

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_LEFT (cards in positions 1-3):** Swap the two R cards with the two cards in the right half (positions 4-6). This moves R cards to the leftmost positions and adjusts other cards accordingly.
  - **BOTH_RIGHT (cards in positions 4-6):** Swap the two R cards with the two cards in the left half (positions 1-3). This moves R cards to the left half.
  - **SPLIT (cards in opposite halves):** [reuse skill: split-case-right-to-left | when: SPLIT | provides: move right card to left half]

- **K3 (Blue):**
  - **BOTH_LEFT (cards in positions 1-3):** Swap the two B cards with the two cards in the right half (positions 4-6). This moves B cards to the leftmost positions and adjusts other cards.
  - **BOTH_RIGHT (cards in positions 4-6):** Swap the two B cards with the two cards in the left half (positions 1-3). This moves B cards to the left half.
  - **SPLIT (cards in opposite halves):** [reuse skill: split-case-right-to-left | when: SPLIT | provides: move right card to left half]

**Applicability:**
- These rules apply when the key is pressed and the cards of the assigned color are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** positions. The same rule is consistently applied for each key and case in the trajectory.

**Unresolved Cases:**
- **K2 (Green):** Not tested in this trajectory; its behavior remains unestablished.
- **Edge Cases:** If the cards of the assigned color are not in the same half or split, further observations are needed to confirm the exact rearrangement logic.

**Evidence:**
- **Trajectory H14** demonstrates that pressing K1 and K3 with the described rules successfully rearranged the queue to match the goal state within the budget. The steps show consistent application of the rules for BOTH_LEFT, BOTH_RIGHT, and SPLIT cases.
