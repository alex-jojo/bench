---
name: q06-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Confirmed rules
- **K2 (B) BOTH_RIGHT**: When both blue cards are in positions 4-6, move the rightmost B to position 2 (H06 step 2, H15).
- **K1 (G) BOTH_LEFT**: When both green cards are in positions 1-3, move the second G to position 6 (H15).
- **K1 (G) SPLIT**: When green cards are split (one in 1-3, one in 4-6), swap positions 4 and 6 (H03 step 3, H09 steps 4/6, H18 step 2).
- **K3 (R) SPLIT**: When red cards are split, move position 6 to front (H14 step 3, H19 step 4).
- **K2 (B) SPLIT**: When blue cards are split, rotate the entire queue left by one (H02 steps 2/4, H19 step 1). *Note: H13 steps 4/6 show conflicting behavior.*
- **K3 (R) SPLIT**: When red cards are split, rotate the entire queue left by one (H02 step 7, H19 step 4). *Note: H12 step 2 shows inconsistent partial rotation.*
### Unresolved rules
- **K1 (G) SPLIT**: H13 step 3 shows G93 (pos6) moved to pos5 instead of swapping 4-6.
- **K3 (R) SPLIT**: H12 step 2 shows rotation of first three and last three elements instead of full left rotation.
- **K2 (B) SPLIT**: H13 steps 4/6 show conflicting rearrangements.
- **K1 (G) BOTH_RIGHT**: No consistent rule found (H03 step 1, H14 steps 1/2 show varying rotations).
- **K3 (R) BOTH_LEFT/BOTH_RIGHT**: Only partial evidence (H14 step 5, H15 step 3 show inconsistent swaps).
- **K2 (B) BOTH_LEFT/BOTH_RIGHT**: Only H04 step 4 and H05 step 1 show partial swaps, no general rule.
### Key observations
- Conflicts in K2/K3 SPLIT rules (H12/H13).
- K1 (G) SPLIT exceptions (H13 step 3).
- K3 (R) SPLIT partial rotation (H12 step 2).