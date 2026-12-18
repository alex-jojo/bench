---
name: tk11-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve V1 (A and B)
- **EQUAL (A = B)**: Apply delta [-1, +1, 0, 0]
- **HIGH (A > B)**: Apply delta [0, +1, 0, 0]
- **LOW (A < B)**: Apply delta [1, -1, 0, 0]

### Valve V2 (B and C)
- **EQUAL (B = C)**: Apply delta [1, -1, 0, +1]
- **HIGH (B > C)**: Apply delta [0, 0, 0, -1]
- **LOW (B < C)**: Apply delta [0, -1, 0, +1]

### Valve V3 (C and D)
- **EQUAL (C = D)**: Apply delta [0, -1, +1, -1]
- **HIGH (C > D)**: Apply delta [0, -1, -1, 0]
- **LOW (C < D)**: Apply delta [0, +1, 0, 0]

### Clamping
After applying the delta, set any tank level to zero if it becomes negative.

