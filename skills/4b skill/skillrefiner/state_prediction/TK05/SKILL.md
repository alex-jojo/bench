---
name: tk05-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1
- **HIGH (A > B):** delta [-1, +1, 0, 0] (TK05/H01, H05, H09)
- **LOW (A < B):** delta [-1, 0, 0, 0] (TK05/H03, H06, H07)
- **EQUAL (A = B):** delta [-1, 0, 0, 0] (TK05/H12)

## Valve V2
- **HIGH (B > C):** delta [0, 0, +1, 0] (TK05/H01, H02, H09)
- **LOW (B < C):** delta [+1, 0, +1, 0] (TK05/H17, H16, H18)
- **EQUAL (B = C):** delta [-1, 0, +1, -1] (TK05/H02, H04, H11)

## Valve V3
- **LOW (C < D):** delta [0, 0, +1, +1] (TK05/H03, H05, H09)
- **HIGH (C > D):** delta [0, -1, 0, -1] (TK05/H04, H08, H14)
- **EQUAL (C = D):** delta [0, 0, 0, +1] (TK05/H09, H10)

## Key Observations
- V2 LOW case delta [+1, 0, +1, 0] confirmed in TK05/H17 and H16 (resolves conflict with TK05/H16 step 2)
- V3 HIGH case delta [0, -1, 0, -1] validated across TK05/H04, H08, H14
- V2 EQUAL case delta [-1, 0, +1, -1] consistent with TK05/H02, H04, H11
- V1 EQUAL case delta [-1, 0, 0, 0] confirmed in TK05/H12 and H03

## Notes
- All deltas applied simultaneously: next_state[i] = max(0, before[i] + delta[i])
- Conflicting deltas (e.g., V2 LOW in TK05/H16) resolved by prioritizing majority traces