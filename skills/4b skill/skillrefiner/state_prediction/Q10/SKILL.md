---
name: q10-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (G)
- **BOTH_LEFT**: Swap both cards in the left half.
- **BOTH_RIGHT**: Swap both cards in the right half.
- **SPLIT**: Move left card to left half, right card to right half.
### K2 (B)
- **BOTH_LEFT**: Swap both cards in the left half.
- **BOTH_RIGHT**: Do nothing (no change).
- **SPLIT**: Move left card to left half, right card to right half.
### K3 (R)
- **BOTH_LEFT**: Swap both cards in the left half.
- **BOTH_RIGHT**: Swap both cards in the right half.
- **SPLIT**: Swap R cards with B cards in the split half (e.g., H09, H18).

## Key observations
- **H07**: K2 in BOTH_RIGHT does nothing (conflict resolved by H12/H17 evidence).
- **H09**: K3 in SPLIT swaps R with B cards (split half rule).
- **H18**: K3 in BOTH_LEFT swaps to split (conflict resolved by H17 evidence).
- **H12**: K2 in BOTH_RIGHT does nothing (confirmed in H12, H17).
- **H17**: K1 in SPLIT moves both to left half (conflict resolved by H07 evidence).
