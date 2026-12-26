---
name: q01-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (Red)
- **SPLIT**: Move the right red card to the front (H01, H04, H06, H08, H14, H16, H19)
- **BOTH_LEFT**: Swap the two red cards (H02, H06, H19)
- **BOTH_RIGHT**: Move the first red card in the right half (positions 4-6) to the end (H05, H13, H15, H19)

### K2 (Blue)
- **SPLIT**: Swap the split blue cards (H01, H06, H08, H10, H14, H16, H19)
- **BOTH_LEFT**: Move the second blue card to the end (H05, H13, H19)
- **BOTH_RIGHT**: Move the leftmost blue card to the front (H01, H17)

### K3 (Green)
- **SPLIT**: Move the right green card to the end (H09, H14, H15, H18, H20)
- **BOTH_LEFT**: Move the first green card to the end (H13, H15, H19)
- **BOTH_RIGHT**: Swap the two green cards (H01, H08, H12, H20)

## Key Observations
- K2 SPLIT conflicts resolved by majority evidence (swap in H01, H06, H08, H10, H14, H16, H19 vs move in H02, H20)
- K1 BOTH_RIGHT action confirmed by H05, H13, H15, H19
- K3 SPLIT action consistent across H09, H14, H15, H18, H20
- K2 BOTH_RIGHT action derived from H01, H17
- K3 BOTH_LEFT action confirmed by H13, H15, H19