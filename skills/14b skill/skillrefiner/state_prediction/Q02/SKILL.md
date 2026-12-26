---
name: q02-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Confirmed rules
**K1 (B)**
- **BOTH_LEFT**: [1,5,3,4,2,6] (H02/H03)
- **SPLIT**: [4,1,2,3,5,6] (H02/H03/H04/H07/H10/H12/H16/H17/H18/H19)
- **BOTH_RIGHT**: [1,2,4,5,6,3] (H02/H03/H04/H12/H14/H16/H18)

**K2 (G)**
- **BOTH_LEFT**: [1,3,4,5,6,2] (H02/H03/H04/H09/H11/H13/H14/H16/H17/H18)
- **SPLIT**: [1,2,6,4,5,3] (H02/H03/H04/H08/H10/H12/H13/H14/H16/H17/H18/H19)

**K3 (R)**
- **SPLIT**: [1,2,3,5,6,4] (H02/H03/H04/H09/H12/H13/H16/H17/H18/H19)
- **BOTH_LEFT**: [3,1,2,4,5,6] (H03/H07/H11/H12/H18/H19)
- **BOTH_RIGHT**: Unresolved (H04/H10/H13/H14/H17 show position-dependent swaps: 1-4, 1-6, 5-6)

### Unresolved cases
- **K1 (B) BOTH_LEFT**: Conflicting outcomes in H07 (swap 2-5) vs H19 (swap 2-5) vs H11 (no change) (H07/H11/H19)
- **K3 (R) SPLIT**: Position-dependent swaps (H13: 4-6 rotate vs H13: 5-6 swap)
- **K2 (G) SPLIT**: Position-dependent swaps (H09: move G to 6 vs H13: swap 3-6 vs H14: swap 3-6)
- **K3 (R) BOTH_RIGHT**: Position-dependent swaps (H04: 1-6 vs H10: 1-4 vs H13: 5-6)

### Key observations
- K1/BOTH_LEFT swaps 2-5 in H07/H11/H19 but leaves queue unchanged in H04 (H04/H07/H11/H19)
- K3/R SPLIT rotates 4-6 in H13 (step 1-2) but swaps 5-6 in H13 (step 6) (H13)
- K2/G SPLIT swaps 3-6 in H08/H13/H14 but swaps 2-6 and 5-6 in H05 (H05/H08/H13/H14)
- K3/R BOTH_RIGHT swaps 1-4 in H04/H10 but swaps 5-6 in H13 (H04/H10/H13)
