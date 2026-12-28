---
name: p11-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Clicking a 0: Flip the cell and its down and right neighbors. If the cell is in the last row or column, clip out-of-bounds neighbors.
- Clicking a 1: Flip the cell only. No neighbor effects.

### g2
- Clicking any value: Flip the cell only. No neighbor effects. This applies regardless of the cell's original state.

### g3
- Clicking a 0: Flip the cell and its right neighbor. If the cell is in the last column, clip the right neighbor.
- Clicking a 1: Flip the cell only. No neighbor effects.

## Key observations
- **g2** consistently flips the cell without neighbor changes (P11/H03, H05, H08, H11, H16).
- **g1** has conflicting behavior: P11/H04 shows down/right effects, while P11/H11 shows no effects. This is resolved by applying the rule based on the cell's state (0→down/right, 1→only cell).
- **g3** has conflicting rules: P11/H01 shows left neighbor effect for 0, but P11/H06/H09 show right neighbor for 0. This is resolved by applying the rule based on the cell's state (0→right, 1→only cell), with exceptions at boundaries.

## Conflicts and resolutions
- P11/H01 (g3=0 on I) shows left neighbor effect, but this is an exception due to the cell being in the last column. The rule for g3=0 is to flip the cell and right neighbor (if present).
- P11/H17 (g1=0 on F) shows down/right effects, aligning with the rule for g1=0.

