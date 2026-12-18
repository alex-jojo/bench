---
name: q09-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Red) rearrangement
- **BOTH_LEFT**: Swap second red card with last card in right half (per H18: positions 2/3 → 3/6)
- **BOTH_RIGHT**: Rotate right half left by one (per H19: positions 4-6 → 3-5)
- **SPLIT**: Move right red card to left half (per H07: position 4 → 1; H16: positions 2/4 → 3/5)

## K2 (Blue) rearrangement
- **BOTH_LEFT**: Move right blue card to end (per H09: position 2 → 6; H15: positions 1/3 → 1/2)
- **BOTH_RIGHT**: Move right blue card to position 4 (per H14: position 5 → 4)
- **SPLIT**: Move right blue card to left half (per H07: position 6 → 1; H15: positions 3/5 → 1/3)

## K3 (Green) rearrangement
- **BOTH_LEFT**: Move left green card to position 2 (per H13: position 4 → 2; H18: position 1 → 2)
- **BOTH_RIGHT**: Move right green card to position 3 (per H14: position 6 → 3; H18: position 5 → 3)
- **SPLIT**: Move right green card to left half (per H07: position 5 → 4; H16: position 4 → 3)

## Unresolved cases
- K2 in BOTH_RIGHT may leave first three cards unchanged (H04 step 5)
- K3 in BOTH_LEFT may move both cards right (H04 step 3)

