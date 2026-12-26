---
name: state-prediction-q02-h03
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K3 (R):** When both red cards are in the left half (positions 1-3), pressing K3 swaps them and moves them to the front. For example, in trajectory H03, pressing K3 with reds at positions 1 and 3 (R84, R30) results in R30 and R84 moving to positions 1 and 2, respectively. A subsequent press with reds in positions 1 and 2 (R30, R84) shifts them to positions 2 and 3, with the third position card (G64) moving to position 1. This suggests a left-half rotation rule for K3 when both reds are in the left half.
  
- **K1 (B):** When both blue cards are in the right half (positions 4-6), pressing K1 moves them to positions 3 and 5. For instance, in trajectory H03, pressing K1 with blues at positions 4 (B65) and 6 (B96) results in B65 moving to position 3 and B96 to position 5. When blues are split (e.g., positions 3 and 5), pressing K1 moves them to positions 4 and 5, respectively.

- **K2 (G):** When both green cards are in the left half (positions 1-3), pressing K2 moves the second green card to the end (position 6). In trajectory H03, pressing K2 with greens at positions 1 (G98) and 2 (G64) results in G64 moving to position 6, while G98 remains at position 1.

**Applicability:**
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key based on the positions of the inspected color's cards. For example, K1's rule for BOTH_RIGHT (blues in positions 4-6) and SPLIT (blues in positions 3 and 5) is supported by trajectory H03.

**Unresolved Cases:**
- The exact behavior of K3 when both reds are in the left half but not in positions 1 and 3 (e.g., positions 2 and 3) is not tested in the provided trajectory. Similarly, K2's behavior when greens are in the right half or split is not observed here. These cases require further data to confirm or refute the rules.

**Evidence:**
- Trajectory H03 demonstrates the above rules through steps involving K1, K2, and K3. For example, K3's left-half rotation and K1's right-to-middle movement of blues are directly observed. The terminal reward of 1 confirms that these rules contributed to achieving the goal.
