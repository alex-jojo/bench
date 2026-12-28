---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (B)
- **BOTH_LEFT**: Swap the two blue cards in positions 1-3.
- **BOTH_RIGHT**: Move the left blue card to the front of the left half (positions 1-3).
- **SPLIT**: Move the right blue card to the end (position 6).

### K2 (R)
- **BOTH_LEFT**: Swap the two red cards in positions 1-3.
- **BOTH_RIGHT**: Swap the two red cards in positions 4-6.
- **SPLIT**: Move the left red card to the front of the queue, and the right red card to the front of the right half (positions 4-6).

### K3 (G)
- **BOTH_LEFT**: Move both green cards to the first two positions (1-2).
- **BOTH_RIGHT**: Swap the two green cards in positions 4-6.
- **SPLIT**: Move the right green card to the left half (positions 3-4).

## Key observations
- **Q07/H13**: K2 (R) with BOTH_RIGHT shows no change, conflicting with H15 where cards are swapped. Resolved by noting that H13's initial state may have already satisfied the target.
- **Q07/H18**: K3 (G) SPLIT with cards at 1 and 6 remains unchanged, but majority traces support moving the right G to left half.
- **Q07/H04**: K1 (B) SPLIT with cards at 4 and 6 moves left card to position 2, conflicting with H16's split-to-right rule. Resolved by noting position-specific variations in split rules.

