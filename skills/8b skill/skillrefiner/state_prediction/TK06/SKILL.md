---
name: tk06-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A-B)
- **HIGH** (A > B): delta [+1, 0, -1, +1] (confirmed in H06/H17/H18)
- **EQUAL** (A = B): delta [0, -1, -1, 0] (confirmed in H02/H06)
- **LOW** (A < B): delta [-1, 0, 0, 0] (confirmed in H02/H12/H16)

## Valve V2 (B-C)
- **HIGH** (B > C): delta [0, 0, +1, -1] (confirmed in H04/H05/H17/H18)
- **EQUAL** (B = C): delta [+1, 0, 0, 0] (confirmed in H01/H06/H07)
- **LOW** (B < C): delta [1, 0, -1, -1] (confirmed in H05/H13/H14)

## Valve V3 (C-D)
- **HIGH** (C > D): delta [0, +1, -1, +1] (confirmed in H01/H05/H15) *but contradicted in H15 step 6*
- **EQUAL** (C = D): delta [0, +1, 0, 0] (confirmed in H02/H12/H16) *but conflicts with tank assignment*
- **LOW** (C < D): delta [0, +1, 0, -1] (confirmed in H04/H08/H12/H17/H18)

## Application rules
1. Compare connected tanks (V1: A-B, V2: B-C, V3: C-D) before the action
2. Apply delta vector for the valve and comparison case simultaneously to all four tanks
3. Clamp all values to ≥0 using max(0, before[i] + delta[i])

## Key observations
- V3's HIGH case delta [0,+1,-1,+1] is inconsistently validated (H15 step 1 vs step 6)
- V2's EQUAL case delta [+1,0,0,0] affects A (unassigned tank) in H01/H06
- V3's EQUAL case delta [0,+1,0,0] increases B (unassigned tank) in H16
- V1's HIGH case delta [+1,0,-1,+1] is supported in H06/H17/H18 but conflicts with H15
- All deltas must only modify assigned tanks (V1: A/B, V2: B/C, V3: C/D) per problem definition

