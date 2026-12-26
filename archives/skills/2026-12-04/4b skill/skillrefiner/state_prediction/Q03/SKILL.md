---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When both cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT), pressing the key swaps them. If split, the key swaps with cards of the other two colors in adjacent positions. When both cards are in the left half (BOTH_LEFT), pressing the key does nothing. When both cards are in the right half (BOTH_RIGHT), pressing the key does nothing. If two cards of the key's color are in SPLIT (one in left half, one in right), press the key to move them to front and back halves (positions 1 and 6 for G, 1 and 5 for B, 1 and 4 for R). When both cards are in the same half (BOTH_LEFT/BOTH_RIGHT), K2 (R) swaps them with the right half cards, and K1 (G)/K3 (B) do not trigger split-specific actions. Clarify that split actions (G17/G36, B52/B48) only apply when cards are in different halves.