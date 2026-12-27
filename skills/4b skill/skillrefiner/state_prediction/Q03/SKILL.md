---
name: q03-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Green)
- **BOTH_LEFT**: Swap the two G cards in positions 1-3 (e.g., G7→2, G49→3 in Q03/H03). 
- **BOTH_RIGHT**: Move G cards from 4-5 to 3-4 (e.g., G97→4, G22→5 in Q03/H16). 
- **SPLIT**: Move left G to front (position 1) and right G to end (position 6) (e.g., G59→1, G44→6 in Q03/H19). 

## K2 (Red)
- **BOTH_LEFT**: Swap R cards with first two of right half (e.g., R76→2, R33→4 in Q03/H05). 
- **BOTH_RIGHT**: No change (e.g., R53→4, R82→5 in Q03/H14). 
- **SPLIT**: Move left R to left half (positions 1-3) and right R to right half (positions 4-6) (e.g., R24→1, R7→6 in Q03/H04). 

## K3 (Blue)
- **BOTH_LEFT**: Swap B cards with first two of right half (e.g., B70→5, B20→3 in Q03/H08). 
- **BOTH_RIGHT**: Move second B to second half (e.g., B35→5 in Q03/H03). 
- **SPLIT**: Move left B to left half (positions 1-3) and right B to right half (positions 4-6) (e.g., B33→1, B35→5 in Q03/H14). 

## Key observations
- Q03/H03: K3 (B) in BOTH_LEFT swaps B70→5, B20→3.
- Q03/H04: K2 (R) in SPLIT moves R24→1, R7→6.
- Q03/H14: K3 (B) in SPLIT swaps B33→1, B35→5.
- Q03/H18: K3 (B) swaps B cards between positions 1-6.
- Q03/H17: K3 (B) in SPLIT swaps B34→6, B70→2.

## Unresolved cases
- K2 (R) in BOTH_LEFT: Conflicting observations between Q03/H07 and Q03/H11 (e.g., R76→2 vs R76→3).
- K1 (G) in SPLIT: Some traces show no change (Q03/H20) while others show movement (Q03/H01).