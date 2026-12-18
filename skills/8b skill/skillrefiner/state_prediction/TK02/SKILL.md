---
name: tk02-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1
- **HIGH** (A > B): [-1, 0, -1, 1] (TK02/H07, H11, H18)
- **EQUAL** (A = B): [1, 0, 0, -1] (TK02/H01, H07, H09, H19)
- **LOW** (A < B): [1, 0, 0, 0] (TK02/H02, H03, H06, H08, H12, H14, H15, H18, H19)

## Valve V2
- **HIGH** (B > C): [-1, 0, 0, 0] (TK02/H01, H02, H03, H05, H07, H10, H12, H13, H14, H15, H16, H17, H18)
- **LOW** (B < C): [-1, +1, 0, +1] (TK02/H01, H02, H03, H04, H06, H08, H12, H13, H14, H15, H16, H17, H18)
- **EQUAL** (B = C): *Unresolved* (no observed transitions in TK02/H02, H03, H13, H17)

## Valve V3
- **HIGH** (C > D): [0, 0, +1, 0] (TK02/H01, H02, H03, H05, H07, H09, H10, H12, H13, H15, H17, H18, H19)
- **EQUAL** (C = D): [-1, -1, +1, 0] (TK02/H01, H04, H07, H11, H17, H19)
- **LOW** (C < D): *Unresolved* (conflicting deltas: [-1,0,-1,0] in TK02/H12, H14, H18 vs. [-1,0,0,0] in TK02/H18, H14)

## Key Observations
- **V1 EQUAL** confirmed as [1,0,0,-1] (TK02/H07) despite conflicting claims in Cluster 101.
- **V2 EQUAL** remains unresolved due to absence in all traces (TK02/H02, H03, H13, H17).
- **V3 LOW** delta is ambiguous due to conflicting evidence in TK02/H12, H14, H18.
