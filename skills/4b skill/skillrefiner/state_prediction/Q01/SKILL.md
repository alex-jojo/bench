---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When a key is pressed:
- Identify the two cards of its assigned color.
- If both are in the same half (BOTH_LEFT/BOTH_RIGHT): swap them to first and last positions of that half.
- If split (SPLIT): swap the left card to the left half's first position and the right card to the right half's first position.

For K1 (R) and K3 (G): when both cards are in the same half, swap them.
For K2 (B): when both cards are in the same half, move the left card to the front.
For K2 (B) split case: move split cards to front in reversed order.
For K3 (G) split case: move right card to end