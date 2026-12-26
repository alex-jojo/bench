---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### SPLIT Rule
When cards are split (one in first half, one in second), move the second-half card to the end. Example: If R35 (first half) and R9 (second half), move R9 to position 6.

### BOTH_RIGHT Rule
When both cards are in second half, swap them. Example: If B33 and B59 in positions 4-6, swap to positions 5-4.

### Branch Determination
- BOTH_LEFT: both cards in 1-3
- BOTH_RIGHT: both cards in 4-6
- SPLIT: one in each half


### Move vs Swap Priority
When both cards of the key's color are in the same half, prioritize move actions over swaps to align with the goal.

### No-Op Recognition
If pressing a key results in no change to the queue, it indicates cards are already in the desired positions. Skip unnecessary steps in this case.

### Order Check in Same Half
When both cards of a key's color are in the same half, ensure their order in the queue matches the goal. Swapping without checking positions can lead to incorrect states.

### Move Action Rules
- **Split**: Move one card to the end (not swap both)
- **Both-Right**: Move one card to the end (not front)
- **Both-Left**: Ensure the move action alters the queue; recheck if no change occurs

### Validation Check
For both-left cases, confirm the move action actually changes the queue position before finalizing the transition.

When using SPLIT for K3 (G), move the right G card to the front. Always verify that rearrangement actions align with the target's specific card positions, especially for cards like B3 and G65.
