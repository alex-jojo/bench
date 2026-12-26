---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

For K1 (B): 
- BOTH_LEFT: Swap cards in positions 2/5
- BOTH_RIGHT: Swap cards in positions 4/5
- SPLIT: Swap cards in positions 1-3 and 4-6 (only when one card is in 1-3 and the other in 4-6)

For K2 (G): 
- BOTH_LEFT: Move second G to position 6
- BOTH_RIGHT: Swap cards in positions 4/6
- SPLIT: Swap cards in positions 2/4 (only when one card is in 1-3 and the other in 4-6)

For K3 (R): 
- BOTH_LEFT: Swap cards in positions 3/6
- BOTH_RIGHT: Swap cards in positions 2/6
- SPLIT: Swap cards in positions 4/6 (only when one card is in 1-3 and the other in 4-6)

When both cards are in the same half (BOTH_LEFT/BOTH_RIGHT), pressing the key swaps their positions. When split, swap their positions only if one card is in 1-3 and the other in 4-6.