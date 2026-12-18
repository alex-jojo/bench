---
name: q05-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Blue)
- **BOTH_LEFT**: Swap left B (position 1/2) with position 3 and right B with position 5 (H11, H10)
- **BOTH_RIGHT**: Move left B to position 1 (H01, H09, H18)
- **SPLIT**: Move left B to position 2 and right B to position 5 (H07, H06); unchanged in H06 step 5 (unresolved)

## K2 (Red)
- **BOTH_LEFT**: Swap left R (position 1/2) with position 2 and right R with position 4 (H11, H10)
- **BOTH_RIGHT**: Move left R to position 2 (H01, H10)
- **SPLIT**: Swap left R with right R (H19, H08); no effect in H07 step 2 (unresolved)

## K3 (Green)
- **BOTH_LEFT**: Move right G to position 6 (H10, H16)
- **BOTH_RIGHT**: Move left G to position 1 (H01, H09, H18)
- **SPLIT**: Move left G to position 1 and right G to position 2 (H01, H18, H20); swap in H13 (unresolved)

## Unresolved cases
- K1 SPLIT: H06 step 5 shows no change
- K2 SPLIT: H07 step 2 shows no change
- K3 SPLIT: H13 shows swap instead of movement

