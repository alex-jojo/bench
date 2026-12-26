---
name: q09-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Key-specific rearrangement rules
#### K1 (R)
- **BOTH_LEFT**: Swap positions 3 ↔ 6 (H02/H18)
- **SPLIT**: Swap positions 1 ↔ 4 (H18/H19)
- **BOTH_RIGHT**: Unresolved (H03/H13 show partial patterns but no consistent rule)

#### K2 (B)
- **BOTH_LEFT**: Rotate left half right once (H08 step 1, H15 step1)
- **BOTH_RIGHT**: Rotate left half left once (H08 step 3, H13 step5)
- **SPLIT**: Swap positions 1 ↔ 5 (H06/H13/H14). Conflicts in H11/H07 resolved by prioritizing majority cases.

#### K3 (G)
- **BOTH_LEFT**: Swap positions 1 ↔ 3 (H08 step4)
- **BOTH_RIGHT**: Swap positions 2 ↔ 4 (H07 step2, H18 step2)
- **SPLIT**: No consistent rule. H02 step7 (no change) and H17 step1 (swap 3↔4) conflict. H19 step6 suggests position-dependent shifts.

## Key observations
- K2 (B) SPLIT resolves conflicts by prioritizing H06/H13/H14 (1↔5) over H11/H07 (position-specific moves)
- K3 (G) SPLIT remains unresolved due to conflicting H02/H17/H19 outcomes
- K1 (R) BOTH_RIGHT lacks sufficient evidence (H03/H13 show partial patterns but no clear rule)
- H08 step4 confirms K3 (G) BOTH_LEFT swaps 1↔3
- H07 step2 and H18 step2 confirm K3 (G) BOTH_RIGHT swaps 2↔4
