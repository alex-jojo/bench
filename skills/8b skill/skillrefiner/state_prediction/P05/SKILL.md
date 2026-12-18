---
name: p05-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph-specific rules

### g2
- **Always toggles only the clicked cell** (confirmed by A→G→A toggles in H09/H19 and C→C in H03/H05). No neighbor interactions.

### g3
- **Toggles the clicked cell and its right neighbor if present** (confirmed by D→E→D in H03/H07, I→I in H10, and E→F→E in H07/H13). If no right neighbor (e.g., I), only the clicked cell is toggled.

### g1
- **Toggles the clicked cell and the cell below it (down) if the clicked cell is 0** (confirmed by F→I in H07/H10, B→E in H03/H11). 
- **Toggles the clicked cell and the cell to the right (right) if the clicked cell is 1** (confirmed by B→C/D in H07, F→I in H07/H10). 
- **If the clicked cell is 1 and has no right neighbor (e.g., H), only the clicked cell is toggled** (H→H in H13).

## Application rules
- **Simultaneous updates**: All changes are applied using the original board state. 
- **Boundary clipping**: Neighbors outside the board are ignored. 
- **No chained clicks**: Each action is isolated. 
- **Unresolved cases**: For g1, the rule for 1-state toggles (e.g., H→H in H13) is explicitly noted but not fully generalized due to limited data.

## Example effects
- Clicking **g2 (A)**: A toggles (0→1 or 1→0), others unchanged. 
- Clicking **g3 (D)**: D and E toggle (0→1 or 1→0), others unchanged. 
- Clicking **g1 (B)**: B and E toggle (if B=0) or B and C (if B=1), others unchanged.
