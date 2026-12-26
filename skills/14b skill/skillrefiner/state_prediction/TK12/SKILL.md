---
name: tk12-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve-specific delta rules per comparison case

#### V1 (A-B)
- **HIGH (A > B)**: [-1, 0, +1, -1] (H02, H03, H05, H07, H08, H15, H18)
- **EQUAL (A = B)**: [-1, 0, 0, 0] (H02, H05, H07, H13)
- **LOW (A < B)**: [-1, 0, +1, 0] (H12, H16, H17, H19) [Unresolved: H16/H17/H19 conflict with H06's D-1]

#### V2 (B-C)
- **HIGH (B > C)**: [1, -1, 0, -1] (H02, H03, H07, H12, H18)
- **EQUAL (B = C)**: [0, 0, +1, 0] (H01, H12, H18)
- **LOW (B < C)**: [0, 0, +1, -1] (H04, H12, H19)

#### V3 (C-D)
- **HIGH (C > D)**: [0, +1, -1, 0] (H01, H05, H13, H15, H18) [Exception: H09 shows B+1 (unassigned to V3)]
- **EQUAL (C = D)**: [0, 0, +1, 0] (H01, H05, H12, H13, H18)
- **LOW (C < D)**: [1, 1, -1, 0] (H10, H12) [Unconfirmed: Only observed in H10/H12; H19's V3 HIGH applied [0,0,0,0] (likely misclassified)]

## Key observations
- **V1 LOW**: Conflicting deltas between H06 (D-1) and H16/H17/H19 (D-0) (H06, H16, H17, H19)
- **V3 HIGH**: H09 shows B+1 (unassigned to V3) despite consistent [0, +1, -1, 0] in other cases (H09, H01, H05, H13, H15, H18)
- **V3 LOW**: Only observed in H10/H12; H19's V3 HIGH applied [0,0,0,0] (possibly misclassified as HIGH) (H10, H12, H19)
- **V2 LOW**: Consistently [0, 0, +1, -1] across H04, H12, H19
- **V1 HIGH/EQUAL**: Fully confirmed by H02, H03, H05, H07, H08, H15, H18
- **V2 HIGH/EQUAL**: Fully confirmed by H02, H03, H07, H12, H18
- **V3 EQUAL**: Fully confirmed by H01, H05, H12, H13, H18
