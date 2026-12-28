---
name: tk10-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1
- **LOW** (A < B): [0, -1, 0, +1] (supported by TK10/H02, H03, H04, H06, H07, H08, H09)
- **EQUAL** (A = B): [0, +1, 0, 0] (supported by TK10/H02, H03, H05)
- **HIGH** (A > B): [1, 0, 0, 0] (supported by TK10/H04, H05, H06, H07, H08, H09)

## Valve V2
- **HIGH** (B > C): [0, -1, 0, -1] (supported by TK10/H04, H05, H06, H09)
- **EQUAL** (B = C): [0, -1, 0, 0] (supported by TK10/H02, H03, H05, H08, H10)
- **LOW** (B < C): [0, 0, 0, 0] (supported by TK10/H08, H09, H10; conflicting H07 is an exception)

## Valve V3
- **LOW** (C < D): [0, 0, 0, -1] (supported by TK10/H02, H03, H06, H08, H09, H10)
- **EQUAL** (C = D): [1, 1, 0, -1] (supported by TK10/H04, H05, H06, H09, H10; conflicting A/B changes are anomalies)
- **HIGH** (C > D): [0, 1, -1, 0] (supported by TK10/H04, H05, H06, H10)

## Key Observations
- V3 LOW case in TK10/H02 (delta [0,0,0,-1]) overrides TK10/H08 (delta [0,0,0,0])
- V2 EQUAL case in TK10/H12 (unexplained D change) is invalid
- V3 EQUAL case in TK10/H10 (A/B changes) is an anomaly but per observed data
- V2 LOW case in TK10/H09 (delta [0,0,0,0]) resolves conflicts with H07 (delta [0,0,0,1])
- V3 LOW case in TK10/H20 (delta [0,0,0,-2]) is an exception to [0,0,0,-1]

## Notes
- All deltas apply simultaneously to [A, B, C, D], clamped to zero if negative.
- Unresolved cases (e.g., V2 EQUAL in H12) are excluded as errors.