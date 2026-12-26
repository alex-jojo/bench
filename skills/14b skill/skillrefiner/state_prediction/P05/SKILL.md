---
name: p05-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
**g1**:
- **Clicked 0 or 1**: Flip the clicked cell. If the clicked cell is not in the last row, also flip its **down** neighbor.
- **Boundary**: If the clicked cell is in the last row (e.g., H, I), only flip the cell itself.

**g2**:
- **Clicked 0 or 1**: Flip the clicked cell only. No neighbor changes.

**g3**:
- **Clicked 0**: Flip the clicked cell. If the cell is not in the last column, flip its **right** neighbor. If the cell is not in the last row, flip its **down** neighbor.
- **Clicked 1**: Flip the clicked cell. If the cell is not in the last column, flip its **right** neighbor. **Do not** flip the down neighbor.
- **Boundary**: If the cell is in the last column (e.g., C, F, I), skip the right neighbor. If in the last row (e.g., G, H, I), skip the down neighbor.

### Key Observations
- **g1 down flip**: Confirmed in H02-3 (B→E), H06-2 (B→E), H10-3 (F→I). H08-3 (H) shows no down flip due to last-row boundary.
- **g3 down flip on 0**: H02-5 (E→H). **No down flip on 1**: H02-4 (D→E, no G), H08-1 (E→F, no H). H07-7 (D→G) may be an outlier or error.
- **g2 consistency**: All observations (H02-2, H05-1, H11-3, H13-1) show only self-flip.
- **g3 right flip**: Consistent in H02-4 (D→E), H05-2 (E→F), H07-4 (D→E). Down flip on 0 only in H02-5 (E→H).