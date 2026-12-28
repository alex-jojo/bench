---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

### V1 Rules
- **LOW (A < B)**: [0, -1, 0, 0] (TK08/H01, H02, H08)
- **EQUAL (A = B)**: [1, -1, -1, 0] (TK08/H01, H05)
- **HIGH (A > B)**: [0, 1, 0, 0] (TK08/H01, H05, H08)

### V2 Rules
- **HIGH (B > C)**: [0, 1, -1, 0] (TK08/H01, H05, H06, H07)
- **EQUAL (B = C)**: [0, -1, 0, 0] (TK08/H16)
- **LOW (B < C)**: [0, -1, 0, 0] (TK08/H02, H08, H09)

### V3 Rules
- **LOW (C < D)**: [0, 0, -1, 1] (TK08/H01, H05, H09)
- **EQUAL (C = D)**: [1, 0, 0, 0] (TK08/H03, H06, H10)
- **HIGH (C > D)**: [0, 0, -1, 0] (TK08/H12, H14, H17) *Note: Conflicting delta [0,0,0,-1] in TK08/H12 invalidates fixed delta assumption*

## Key Observations
- **V3 HIGH conflict**: TK08/H12 (C=3, D=2) shows delta [0,0,0,-1] (D-1) vs TK08/H17 (C=3, D=2) shows delta [-1,0,-1, +1] (A-1, C-1, D+1). Resolved as unresolved due to inconsistent outcomes.
- **V2 EQUAL resolution**: TK08/H16 confirms delta [0,-1,0,0] overrides TK08/H13's [-1,-1,0,0] as invalid.
- **V3 LOW consistency**: Delta [0,0,-1,1] confirmed in TK08/H19, H20, H19 step 4.
- **V2 HIGH consistency**: Delta [0,1,-1,0] consistent across TK08/H06, H07, H14.

## Notes
- All deltas applied simultaneously, clamped to [0, ∞).