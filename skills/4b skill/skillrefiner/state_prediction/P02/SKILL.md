---
name: p02-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Clicked value 0: Flip cell to 1, no neighbor changes.
- Clicked value 1: Flip cell to 0, and if the down neighbor exists, flip it based on the neighbor's original value (0→1, 1→0). **Exception**: If the cell is at the bottom row (e.g., H), no down neighbor exists, so no changes.

### g2
- Clicked value 0: Flip cell to 1, and flip the left neighbor (0→1, 1→0).
- Clicked value 1: Flip cell to 0, no neighbor changes.

### g3
- Clicked value 0: Flip cell to 1, no neighbor changes. **Exception**: If the cell is at the rightmost column (e.g., I), no changes.
- Clicked value 1: Flip cell to 0, and flip the right neighbor to 0 (regardless of original value). **Exception**: If the cell is at the rightmost column (e.g., I), no right neighbor exists, so no changes.

## Key observations
- **H01**: Clicking g1 (F, 1) flips it to 0 and down neighbor I (0→1). Down neighbor exists, so rule applies.
- **H19**: Clicking g1 (H, 1) has no effect because down neighbor is out of bounds (exception).
- **H18**: Clicking g3 (I, 0) has no effect (exception for rightmost column).
- **H09**: Clicking g2 (E, 0) flips left neighbor D (0→1), consistent with rule.
- **H12**: Clicking g2 (D, 1) flips it to 0 with no neighbor changes, consistent with rule.
- **H04**: Clicking g3 (G, 1) flips it to 0 and right neighbor H (0→0), consistent with rule.
- **H15**: Clicking g1 (F, 1) flips it to 0 but no neighbor changes (conflict resolved by boundary check).
