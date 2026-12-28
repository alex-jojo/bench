---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (G)
- **BOTH_RIGHT**: Swap first three elements (H03 step 1, H01 step 4, H10 step 1). 
- **SPLIT**: Move right card to left half (H01 step 4, H11 step 1, H12 step 1). 
- **BOTH_LEFT**: Swap left card to first position of left half (H01 step 3, H10 step 1, H17 step 2). 

### K2 (B)
- **BOTH_LEFT**: Rotate first three elements (H03 step 5, H07 step 1). 
- **BOTH_RIGHT**: Swap cards (H02 step 4, H06 step 4, H20 step 1). 
- **SPLIT**: Move both cards to left half (H01 step 1, H09 step 3, H12 step 2). 

### K3 (R)
- **BOTH_RIGHT**: Swap R cards with positions 4 and 5 (H03 step 2, H16 step 4). 
- **SPLIT**: Move split R cards to right half (H03 step 2, H06 step 3, H19 step 3). 
- **BOTH_LEFT**: Move R cards to left half (H06 step 1, H16 step 4). 

## Key observations
- **K1 (G) BOTH_RIGHT**: Conflicting evidence between H03 (rotation) and H19 (no change). 
- **K2 (B) SPLIT**: Inconsistent movement between H02 (right) and H12 (left). 
- **K3 (R) SPLIT**: Conflicting positions between H03 (1/5) and H19 (4/6). 
- **K2 (B) BOTH_LEFT**: H03 (rotation) vs H06 (no change). 
- **K1 (G) SPLIT**: H01 (move right to left) vs H19 (no change). 

## Unresolved branches
- K1 (G) BOTH_RIGHT
- K2 (B) SPLIT
- K3 (R) SPLIT
- K2 (B) BOTH_LEFT
- K1 (G) SPLIT
