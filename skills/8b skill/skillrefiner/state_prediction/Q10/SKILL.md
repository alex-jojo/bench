---
name: q10-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Green) behavior
- **BOTH_LEFT**: Swap cards to adjacent positions within the left half (positions 1-3). Example: positions 1/2 → 2/3 (H03), positions 2/3 → 3/4 (H01).
- **BOTH_RIGHT**: Swap cards to adjacent positions within the right half (positions 4-6). Example: positions 4/5 → 5/6 (H01), positions 4/6 → 5/6 (H14).
- **SPLIT**: Move left card to position 3 (H10), but conflicting behavior observed in H19 (left card to 4). **Unresolved**.

## K2 (Blue) behavior
- **BOTH_LEFT**: Swap left card with right half's end. Example: positions 1/3 → 1/5 (H03), positions 1/2 → 1/4 (H05).
- **BOTH_RIGHT**: No change (H03), but H02 shows left card moved to position 1. **Unresolved**.
- **SPLIT**: Swap cards to opposite halves. Example: positions 2/4 → 3/6 (H13), positions 1/5 → 1/4 (H05). **Conflicts with H19 (no change)**.

## K3 (Red) behavior
- **BOTH_LEFT**: Move right card to position 6 (H03), left card to position 2 (H08). Example: positions 1/2 → 1/6 (H03), positions 2/3 → 1/6 (H18).
- **BOTH_RIGHT**: Move both cards to front, preserving order. Example: positions 4/5 → 1/2 (H09), positions 5/6 → 1/2 (H10). **Conflicts with H16 (left card to 5)**.
- **SPLIT**: Move left card to position 3 (H10), but conflicting behavior in H19 (left card to 4) and H10 (left card to 1). **Unresolved**.

## General rules
- **Same-half swaps**: For BOTH_LEFT/BOTH_RIGHT, adjacent swaps within the half (e.g., 4/6 → 5/6 for K1). 
- **Split swaps**: For SPLIT, cards are moved to opposite halves (K2) or ambiguous positions (K1/K3). 
- **Unresolved cases**: K3 split, K2 both_right, K3 both_right. 

