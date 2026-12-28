---
name: p05-next-state
description: Predict the complete state after one action.
---
## Transition rules
### g1
- Flips the clicked cell.
- If the clicked cell is 1, applies neighbor_table [0,1,0,1] to the down neighbor (00→0, 01→1, 10→0, 11→1).
### g2
- Flips the clicked cell independently regardless of its state.
- Unresolved exception: Clicking g2 on 0 (e.g., A) may affect the cell above (e.g., D) in some cases (e.g., H11), conflicting with general rule.
### g3
- Flips the clicked cell.
- If the clicked cell is 1, applies neighbor_table [0,0,1,1] to the right neighbor (00→0, 01→0, 10→1, 11→1).

## Key observations
- g1: Down neighbor affected based on (clicked, neighbor) pairs (H06, H03, H17).
- g2: Conflicting evidence in H11 (affects cell above when clicked as 0) vs general rule (H01, H05, H09).
- g3: Right neighbor affected when clicked as 1 (H06, H03), no effect when clicked as 0 (H08, H19).
