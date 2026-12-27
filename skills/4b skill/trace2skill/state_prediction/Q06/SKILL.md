---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. For any key press:
   - Identify the two cards of the inspected color
   - Check their positions:
      - BOTH_LEFT: both in 1-3
      - BOTH_RIGHT: both in 4-6
      - SPLIT: one in each half
2. Apply rearrangement rule based on case:
   - BOTH_LEFT/BOTH_RIGHT: swap the two cards within their half
   - SPLIT: swap the two cards between halves (front→back and back→front)
3. Always verify the action changes the queue state before proceeding

### Color-specific rearrangement rules

1. **K1 (G)**: 
   - BOTH_LEFT: Swap G cards in positions 1-3.
   - BOTH_RIGHT: Swap G cards in positions 4-6.
   - SPLIT: Swap G cards between halves (one in 1-3, one in 4-6). Always confirm both G cards exist in the queue.

2. **K2 (B)**: 
   - BOTH_LEFT: Swap B cards in positions 1-3.
   - BOTH_RIGHT: Swap B cards in positions 4-6.
   - SPLIT: Swap B cards between halves (positions 1-3 and 4-6). Ensure only B cards are affected.

3. **K3 (R)**: 
   - BOTH_LEFT: Swap R cards in positions 1-3.
   - BOTH_RIGHT: Swap R cards in positions 4-6.
   - SPLIT: Swap R cards between halves (positions 1-3 and 4-6). Validate both R cards are present.

### Verification checklist
1. Confirm exact positions of target color cards before pressing.
2. Ensure rearrangement only affects the two target cards.
3. Avoid unintended swaps of non-target cards.
