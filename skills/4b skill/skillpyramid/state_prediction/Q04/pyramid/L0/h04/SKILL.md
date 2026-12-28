---
name: state-prediction-q04-h04
description: |
  Skill Output
---

### Skill Output

**Rules Supported:**
- **K1 (R):** When both R cards are split (one in each half), the right R card is moved to the left half, and the left R card is moved to the right half.
- **K2 (G):** When both G cards are split, the right G card is moved to the left half, and the left G card is moved to the right half.
- **K3 (B):** When both B cards are split, the right B card is moved to the left half, and the left B card is moved to the right half.

**Applicability:**
- These rules apply when the two cards of the inspected color are split (one in each half). If both cards are in the same half, the rule is not triggered (e.g., BOTH_LEFT or BOTH_RIGHT).
- The rule for SPLIT (split cards) is to swap the positions of the two cards, moving the right card to the left half and the left card to the right half.

**Unresolved Cases:**
- The rule for SPLIT may not always result in a clear swap, as seen in some steps where the right card remains in the right half (e.g., K2 in step 2). This suggests alternative interpretations or exceptions not fully captured by the rule.

**Trajectory Evidence:**
- **H04:** The sequence of key presses and resulting queue changes align with the SPLIT rule for K1, K2, and K3. For example, pressing K1 (R) when split moves the right R to the left half, and pressing K2 (G) when split moves the right G to the left half.

**Conclusion:**
The observed behavior supports the rule that when two cards of the inspected color are split, the right card is moved to the left half, and the left card is moved to the right half. This rule applies consistently across the trajectories, though some edge cases may require further clarification.
