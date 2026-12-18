---
name: q04-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Red)
- **BOTH_LEFT**: When both R cards are in positions 1-3, swap the rightmost R with position 1 (evidenced in H07, H11). If both R cards are in positions 4-6, swap the rightmost R with position 1 (H05, H12). 
- **BOTH_RIGHT**: Swap the rightmost R with position 1 (H01, H05, H12). 
- **SPLIT**: Move the right R card left by one position (H04, H18). If the right R is in position 6, no effect (H08).

## K2 (Green)
- **BOTH_LEFT**: Swap the rightmost G with position 4 (H07, H11). 
- **BOTH_RIGHT**: Move the rightmost G to position 1 (H01, H02, H12). If both G cards are in positions 1-3, move the right G to position 5 (H04). 
- **SPLIT**: Move the right G card left by one position (H04, H15). If the right G is in position 6, no effect (H08).

## K3 (Blue)
- **BOTH_LEFT**: Reverse the order of both B cards and move them to the front (H01, H07). If both B cards are in positions 4-6, swap them with positions 1 and 3 (H07). 
- **BOTH_RIGHT**: Swap the rightmost B with position 3 (H07, H12). 
- **SPLIT**: If the right B is in position 6, no effect (H08). Otherwise, move the right B to position 4 (H15, H19). If the right B is in position 4, move it to position 6 (H15). 

## Unresolved Cases
- K1 in BOTH_LEFT with overlapping cards (H06). 
- K2 in BOTH_LEFT with split behavior (H10). 
- K3 in SPLIT with position 6 (H08, H15). 

