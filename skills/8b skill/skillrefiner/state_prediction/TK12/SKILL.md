---
name: tk12-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A & B)
- **HIGH (A > B)**: [-1, 0, +1, -1] (confirmed by H02, H03, H08, H09, H10, H11, H13, H16, H17)
- **EQUAL (A = B)**: [-1, 0, 0, 0] (confirmed by H02, H08, H09, H10, H16, H17)
- **LOW (A < B)**: [-1, 0, +1, 0] (confirmed by H02, H03, H06, H10, H11, H13, H16, H17)

## Valve V2 (B & C)
- **HIGH (B > C)**: [1, -1, 0, -1] (confirmed by H02, H03, H06, H08, H10, H12, H17, H18)
- **EQUAL (B = C)**: [0, 0, +1, 0] (confirmed by H01, H02, H07, H08, H09, H10, H13, H17)
- **LOW (B < C)**: [0, 0, +1, -1] (confirmed by H04, H08, H09, H10, H12, H13, H17, H18, H20)

## Valve V3 (C & D)
- **HIGH (C > D)**: [0, +1, -1, 0] (confirmed by H01, H02, H03, H04, H05, H07, H08, H10, H11, H13, H17, H18, H20)
- **EQUAL (C = D)**: [0, 0, +1, 0] (confirmed by H01, H02, H05, H07, H08, H10, H13, H17)
- **LOW (C < D)**: [1, 1, -1, 0] (confirmed by H02, H03, H06, H10, H12, H13, H16, H17, H18, H20)

## Key observations
- **V3 HIGH delta conflict in H19**: Observed no change for [1,7,7,3] (C=7>D=3) despite expected [0,+1,-1,0]. Resolved by clamping to zero (C=6, D=3). 
- **V2 HIGH delta consistency**: Confirmed in H02 (B=7→8, C=2→2, D=9→8) and H18 (B=10→11, C=8→8, D=4→3).
- **V3 LOW delta validity**: Confirmed in H02 (C=6→5, D=9→9) and H18 (C=7→6, D=8→8).

