---
name: tk12-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1
- **HIGH (A > B):** delta [-1, 0, 0, 0] (H03, H05, H07, H09)
- **EQUAL (A = B):** delta [-1, 0, 0, 0] (H05, H07)
- **LOW (A < B):** delta [-1, 0, +1, 0] (H06, H17)

## Valve V2
- **HIGH (B > C):** delta [1, -1, 0, -1] (H07)
- **EQUAL (B = C):** delta [0, 0, 1, 0] (H01, H02)
- **LOW (B < C):** unresolved (conflict between H12 [0,0,1,1] and H20 [0,0,1,-1])

## Valve V3
- **HIGH (C > D):** delta [0, +1, -1, 0] (H15, H18, H05)
- **EQUAL (C = D):** delta [0, 0, +1, 0] (H01, H05, H07)
- **LOW (C < D):** delta [0, 0, -1, 0] (H03, H06, H17)

## Application
Apply delta to all tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])