---
name: state-prediction-q04-h02
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for key presses are as follows:

- **K2 (G)**: When both G cards are in the second half (BOTH_RIGHT), they are swapped to the front and back. For example, in step 1, G98 (position 6) moves to position 1, and G27 (position 4) moves to position 5.

- **K3 (B)**: When B cards are split (SPLIT), the card in the second half (position 6) is moved to position 4. In step 2, B98 (position 6) moves to position 4. In step 4, B23 (position 6) moves to position 4.

- **K1 (R)**: When R cards are split (SPLIT), the card in the second half (position 6) is moved to position 5. In step 3, R99 (position 6) moves to position 5.

**Unresolved Cases:**
- The rule for K3 (B) when both cards are in the second half (BOTH_RIGHT) is not explicitly tested in the provided trajectories. Similarly, the rule for K1 (R) when both cards are in the second half (BOTH_RIGHT) is not observed in the steps.

**Evidence:**
- Trajectory H02 confirms that pressing K2 (G) swaps G cards to front/back when both are in the second half.
- Pressing K3 (B) moves the second-half B card to position 4 when split.
- Pressing K1 (R) moves the second-half R card to position 5 when split.

**Conclusion:**
The rules are consistent with the observed steps, but further testing is needed for untested cases (e.g., BOTH_RIGHT for K3 and K1). The split rules for K3 and K1 involve moving the second-half card to specific positions, while K2's rule for BOTH_RIGHT swaps the cards to front/back.
