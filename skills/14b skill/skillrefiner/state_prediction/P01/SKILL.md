---
name: p01-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
- **g1**: Always toggles the clicked cell (0↔1) regardless of its original value. No neighbor changes.
- **g2**: Toggles the clicked cell. If the clicked cell was **1**, also toggles the **right neighbor** (if it exists).
- **g3**: Toggles the clicked cell. If the clicked cell was **1**, toggles the **left neighbor** (if it exists), else toggles the **right neighbor** (if it exists). Clicking **0** only toggles the cell.

### Key Observations
- **g1** always flips only the clicked cell (confirmed in H01, H06, H13, H17, H20).
- **g2** flips the cell and right neighbor **only when clicked on 1** (H07, H14 step 4, H17 step 8). Clicking **0** flips only the cell (H02, H12, H13, H17 step 1).
- **g3** flips the cell and **left neighbor** (if present) when clicked on **1** (H07, H11 step 2, H17 step 6). If no left neighbor (e.g., column 1), flips the **right neighbor** (H11 step 4). Clicking **0** flips only the cell (H02, H12, H17 step 1, H20).
- **Exceptions**: H14 step 6 (clicking g3 on 0 toggles cell below F) may be an outlier or misrecorded, as no other g3/0 cases show neighbor changes.

### Simultaneous Updates
- All changes occur **simultaneously** based on the **original** state before the click.
- **Boundary clipping**: Neighbors outside the board are ignored (e.g., column 1 has no left neighbor, column 3 has no right neighbor).
- **No chained clicks**: Only the initial action is applied; no further triggers from updated cells.

### Example
Clicking **C (g3, 1)**:
- Toggles **C** (1→0) and **B** (left neighbor, 1→0) if present. If **C** were in column 1, toggles **D** (right neighbor) instead.
Clicking **D (g3, 0)**:
- Only toggles **D** (0→1), no neighbor changes.
Clicking **G (g2, 1)**:
- Toggles **G** (1→0) and **H** (right neighbor, 1→0).