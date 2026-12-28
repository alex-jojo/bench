---
name: state-prediction-q02-h01
description: |
  The skill identifies that each key press swaps the two cards of its assigned color with the two cards of the color inspected by the other key. For example:
---

The skill identifies that each key press swaps the two cards of its assigned color with the two cards of the color inspected by the other key. For example:

- **K1 (B)**: When both B cards are in the left half (positions 1–3), the two B cards are swapped with the two G cards (inspection color of K2). This is evident in the first step, where G68 and G79 swapped positions after K1.
- **K2 (G)**: When G cards are split (one in each half), the two G cards are swapped with the two R cards (inspection color of K3). This occurs in the second step, where R44 and R18 swapped positions after K2.
- **K3 (R)**: When R cards are split (one in each half), the two R cards are swapped with the two B cards (inspection color of K1). This is seen in the third step, where B5 and B54 swapped positions after K3.

**Rules Supported:**
- **K1 (B)**: When both B cards are in the left half (BOTH_LEFT), swap B cards with G cards.
- **K2 (G)**: When G cards are split (SPLIT), swap G cards with R cards.
- **K3 (R)**: When R cards are split (SPLIT), swap R cards with B cards.

**Unresolved Cases:**
- The rule for K1 when both B cards are in the right half (BOTH_RIGHT) is not tested in the provided trajectories.
- The rule for K2 when both G cards are in the right half (BOTH_RIGHT) is untested.
- The rule for K3 when both R cards are in the right half (BOTH_RIGHT) is untested.

**Citations:**
- Trajectory H01, steps 1–5 demonstrate the swapping of color pairs based on the key's inspection color and the split/position of the cards.
