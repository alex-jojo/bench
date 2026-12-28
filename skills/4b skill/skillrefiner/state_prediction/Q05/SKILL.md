---
name: q05-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (Blue)
- **BOTH_LEFT**: Swap both blue cards to front of left half (positions 1 and 2). Example: H02 step 3 moves B to 1 and 5.
- **BOTH_RIGHT**: Move one blue card to front of right half (position 1) and leave the other in position 5 (H11 step 1).
- **SPLIT**: Swap split blue cards to front of left half and front of right half (positions 2 and 5, H03 step 2).

### K2 (Red)
- **BOTH_LEFT**: Swap red cards with blue cards in right half (H05 step 1).
- **BOTH_RIGHT**: Swap red cards with blue cards in left half (H12 step 1).
- **SPLIT**: No action (H03 step 2, H09 step 1).

### K3 (Green)
- **BOTH_LEFT**: Move green cards to positions 1 and 2 (H01 step 1, H15 step 1).
- **BOTH_RIGHT**: Move green cards to positions 1 and 6 (H02 step 2, H09 step 1).
- **SPLIT**: Swap left green to front of left half and right green to front of right half (H05 step 2, H13 step 1).

## Key observations
- K3 in BOTH_RIGHT conflicts in H09 (G to 1 and 5 vs. H02's 1 and 6).
- K1 in SPLIT sometimes leaves cards split (H04 step 5).
- K2 in SPLIT consistently no action (H03, H09).
