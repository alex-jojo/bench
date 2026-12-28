---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (R)
- **BOTH_LEFT**: Leave both cards in the left half (positions 1-3). 
- **BOTH_RIGHT**: Swap both cards to the left half (positions 1-3). 
- **SPLIT**: Move left R card to left half (positions 1-3), right R card to right half (positions 4-6). 

### K2 (G)
- **BOTH_LEFT**: Swap both cards to the middle (positions 3-4). 
- **BOTH_RIGHT**: Move both cards to the left half (positions 3-4). 
- **SPLIT**: Swap the other color's (R) cards if they are split. 

### K3 (B)
- **BOTH_LEFT**: Swap both cards to the middle (positions 2-4). 
- **BOTH_RIGHT**: Move both cards to the left half (positions 3-5). 
- **SPLIT**: Swap the other color's (R) cards if they are split. 

## Key observations
- **Q11/H01**: K2 (G) in BOTH_RIGHT moves to positions 3-4. 
- **Q11/H04**: K2 (G) in SPLIT swaps R cards when R is split. 
- **Q11/H16**: K3 (B) in SPLIT swaps B cards when B is split. 
- **Q11/H11**: K3 (B) in SPLIT does not act when other color is not split. 
- **Q11/H19**: K1 (R) SPLIT consistently moves left to left, right to right. 

## Conflicts resolved
- K2 (G) SPLIT: Only swaps other color's cards when they are split (e.g., Q11/H04). 
- K3 (B) SPLIT: Only swaps other color's cards when they are split (e.g., Q11/H16). 
- K1 (R) SPLIT: Left card moves left, right card moves right (Q11/H19). 
