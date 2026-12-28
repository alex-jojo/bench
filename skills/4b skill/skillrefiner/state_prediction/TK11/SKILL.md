---
name: tk11-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve Rules

### V1 (A/B)
- HIGH (A > B): [0, +1, 0, 0] (B increases by 1)
- EQUAL (A = B): [-1, +1, 0, 0] (A decreases by 1, B increases by 1)
- LOW (A < B): [+1, -1, 0, 0] (A increases by 1, B decreases by 1)

### V2 (B/C)
- HIGH (B > C): [0, 0, -2, 0] (C decreases by 2)
- LOW (B < C): [0, -1, 0, +1] (B decreases by 1, D increases by 1)
- EQUAL (B = C): [1, -1, 0, +1] (A increases by 1, B decreases by 1, D increases by 1)

### V3 (C/D)
- HIGH (C > D): [0, 0, -1, 0] (C decreases by 1)
- LOW (C < D): [0, +1, 0, 0] (B increases by 1)
- EQUAL (C = D): [0, -1, +1, -1] (B decreases by 1, C increases by 1, D decreases by 1)

## Key Observations
- V2 HIGH delta [0, 0, -2, 0] confirmed in TK11/H01 and H06
- V3 HIGH delta [0, 0, -1, 0] resolved from TK11/H01 and H06
- V3 LOW delta [0, +1, 0, 0] supported by TK11/H02, H04, and H09
- V2 LOW delta [0, -1, 0, +1] confirmed in TK11/H04 and H09
- V1 HIGH delta [0, +1, 0, 0] from TK11/H03, H04, and H07
- V3 EQUAL delta [0, -1, +1, -1] from TK11/H02 and H09

## Unresolved Cases
- V3 HIGH case remains inconsistent between TK11/H06 [0,-1,-1,0] and TK11/H10 [-1,0,0,0] (conflict unresolved)
- V2 HIGH case shows conflicting deltas in TK11/H15 [0,0,+1,-1] vs [0,0,0,-1] (conflict unresolved)