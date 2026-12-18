---
name: q11-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (R) rules
- **BOTH_LEFT**: No effect if both cards in positions 1-3 (e.g., H10, H17). If both in positions 4-6, swap with first two cards in first half (H10: positions 4-5 → 1-2, H20: 5→2). 
- **BOTH_RIGHT**: Move left card to position 2, right card to position 4 (H01: 5→2, H06: 4→2, H17: 3→2). 
- **SPLIT**: Move left card to position 1 (H04: 3→1, H12: 6→3), but inconsistent in H08 step 1 (no change) and H15 (conflict). 

## K2 (G) rules
- **BOTH_LEFT**: Shift both cards right by one (H01: 1→2, H14: 2→3, H15: 1→2). 
- **BOTH_RIGHT**: Move left card to position 3, right card to position 4 (H01: 4→3, H06: 5→4, H17: 1→3). 
- **SPLIT**: No effect (H11: 3-5 unchanged, H18: 2-5 unchanged), but swaps positions 4-6 in H04 (conflict). 

## K3 (B) rules
- **BOTH_LEFT**: Move left card to right half (H01: 1→4, H14: 1→4). If both in positions 1-3, swap with first two cards in second half (H10: 1-3 → 4-5). 
- **BOTH_RIGHT**: Leave unchanged (H01: 4-5, H20: 4-5), but conflicts with H13 (movement to 3-4). 
- **SPLIT**: Swap left and right cards between halves (H06: 3-5 → 2-4, H12: 4-5 → 6-3), but inconsistent in H03 (movement to 2-5) and H17 (no change). 

## Unresolved cases
- K1/SPLIT: Conflicts between H08 (no change) and H04/H12 (movement). 
- K2/SPLIT: Conflicts between H04 (swap) and H11/H18 (no change). 
- K3/BOTH_RIGHT: Conflicts between H01 (movement) and H20 (no change). 

## Key observations
- **H01**: K2/BOTH_RIGHT moves left G to 3, K3/BOTH_LEFT moves left B to 4. 
- **H04**: K2/SPLIT swaps 4-6, K3/BOTH_LEFT swaps 1-4. 
- **H10**: K3/BOTH_LEFT swaps 1-3 with 4-5. 
- **H12**: K3/SPLIT swaps left B to right half and vice versa. 
- **H17**: K1/BOTH_RIGHT moves left R to 2, K3/SPLIT swaps 2-4. 
- **H20**: K2/BOTH_RIGHT moves G to 3-4, K3/BOTH_LEFT swaps B to 2-4. 
