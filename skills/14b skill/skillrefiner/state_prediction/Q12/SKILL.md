---
name: q12-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Key-specific rules

#### K1 (B)
- **BOTH_LEFT**: Swap positions 2 ↔ 4 (H01 step 2, H03 step 1, H04 step 1, H15 step 1)
- **SPLIT**: Toggle blue cards between [2,5] ↔ [1,3] (H05 steps 3-4). Exception: H16 step 2 shows rotation of first three positions, but no further evidence.
- **BOTH_RIGHT**: No consistent rule. H12 step 1 swaps B cards in positions 4/6 → 3/5; H16 step 3 swaps positions 3-6. Unresolved (H12/H16).

#### K2 (G)
- **SPLIT**: Swap positions 3 ↔ 6 (H07 step 2, H10 step 3, H15 step 2, H16 step 1). Conflict: H20 step 4 shows 1-4 and 3-6 swaps.
- **BOTH_LEFT**: Move leftmost G to front and rightmost G to pos6 (H17 step 2, H19 step 1). Conflict: H14 step 2 shows different behavior.
- **BOTH_RIGHT**: Inconsistent. H09 step 1 moves G to front; H12 step 5 leaves queue unchanged. Unresolved (H09/H12).

#### K3 (R)
- **BOTH_LEFT**: Shift red cards rightward in left half (H05 steps 1-2, H09 step 6). H16 step 5 shows swapping and moving non-R card.
- **SPLIT**: Unresolved. H01 step 1 moves right R to 4; H14 steps 1-4 show incremental movement; H15 step 4 swaps 1-6.
- **BOTH_RIGHT**: Swap positions 1 ↔ 6 (H15 step 4, H20 step 1). H10 step 4 confirms this.

## Key observations
- K1 SPLIT toggle supported by H05 (positive), H16 step 2 is an exception.
- K2 SPLIT 3↔6 supported by H07/H10/H15 (positive), H20 step 4 is conflicting.
- K3 BOTH_RIGHT 1↔6 swap confirmed by H15/H20 (positive), H10 step 4 aligns.
- K2 BOTH_LEFT rule from H17/H19 (positive), H14 step 2 contradicts.
- K3 SPLIT rules remain unresolved due to conflicting traces (H01, H14, H15).