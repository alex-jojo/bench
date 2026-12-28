---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

### V1 (A/B tanks)
- HIGH (A > B): [1, 0, 0, 0] (from TK04/H06, H02, H09)
- EQUAL (A = B): [-1, 0, 0, 0] (from TK04/H02, H05)
- LOW (A < B): [0, 1, 0, 0] (from TK04/H09, H04)

### V2 (B/C tanks)
- HIGH (B > C): [0, -1, 1, 0] (from TK04/H16, H15, H20)
- EQUAL (B = C): [0, 1, 1, 0] (from TK04/H10, H17)
- LOW (B < C): [0, 0, 0, 0] (from TK04/H04, H15, H18)

### V3 (C/D tanks)
- HIGH (C > D): [0, 0, 0, 1] (from TK04/H06, H12, H18)
- EQUAL (C = D): [0, 0, 0, 0] (from TK04/H12, H18)
- LOW (C < D): [1, 0, 1, -1] (from TK04/H01, H08, H18)

## Key observations
- V3 LOW case resolves to [1, 0, 1, -1] (TK04/H01, H08) despite valve assignment conflicts
- V2 HIGH case resolves to [0, -1, 1, 0] (TK04/H16) overriding conflicting traces
- V1 HIGH case correctly affects only A (TK04/H06, H02)
- V2 LOW case correctly has no effect (TK04/H04, H15)
- V3 HIGH case correctly affects only D (TK04/H06, H12)
- V3 EQUAL case correctly has no effect (TK04/H12, H18)

## Notes
- All deltas applied simultaneously to all four tanks
- Resulting levels clamped to zero if negative
- Conflicting traces resolved by observed outcomes