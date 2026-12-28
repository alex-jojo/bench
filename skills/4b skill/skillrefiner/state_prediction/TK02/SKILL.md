---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

### V1
- **HIGH** (A > B): delta [-1, 0, -1, +1] (TK02/H01, H03, H07)
- **EQUAL** (A = B): delta [1, 0, 0, -1] (TK02/H07, H08)
- **LOW** (A < B): delta [1, 0, 0, 0] (TK02/H03, H04, H08)

### V2
- **LOW** (B < C): delta [-1, +1, 0, +1] (TK02/H01, H03, H08)
- **HIGH** (B > C): delta [-1, 0, 0, 0] (TK02/H07, H15)
- **EQUAL** (B = C): delta [0, 0, +1, 0] (TK02/H02, H08)

### V3
- **LOW** (C < D): delta [0, 0, -1, 0] (TK02/H03, H07, H16)
- **EQUAL** (C = D): delta [-1, -1, +1, 0] (TK02/H01, H05)
- **HIGH** (C > D): delta [0, 0, +1, 0] (TK02/H01, H06, H10)

## Key observations
- V2 LOW delta resolved to [-1, +1, 0, +1] (TK02/H01, H03, H08)
- V3 LOW delta resolved to [0, 0, -1, 0] (TK02/H07, H16, H18)
- V1 HIGH delta consistent across TK02/H01, H03, H07
- V2 HIGH delta [-1, 0, 0, 0] (TK02/H07, H15) resolves conflicts with H14
- V3 EQUAL delta [-1, -1, +1, 0] (TK02/H01, H05) overrides H10 step 3

confidence:0.92