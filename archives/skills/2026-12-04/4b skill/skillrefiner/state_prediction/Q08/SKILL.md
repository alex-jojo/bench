---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When a key is pressed:
- If the two cards of the inspected color are in positions 4-6 (BOTH_RIGHT), move them to the front.
- If they are split (one in each half), swap them between halves (left card moves to position 4, right card moves to position 3).
- If both are in 1-3 (BOTH_LEFT), do nothing.

Other cards are rearranged based on the key's color and the positions of the color cards during the press. However, if the cards do not meet the case criteria (BOTH_LEFT/BOTH_RIGHT/SPLIT), the key press has no effect and does not alter the queue.

For split cases (one card in each half), pressing the key swaps the cards between halves (left to right or right to left). For same-half cases, swap the two cards within that half.