---
name: tk08-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A and B)
- **HIGH (A > B):** [0, +1, 0, 0] (confirmed by H01, H05, H08, H12, H14)
- **LOW (A < B):** [0, -1, 0, +1] (confirmed by H01, H05, H08, H12, H13, H17)
- **EQUAL (A = B):** Unresolved (conflicting deltas: [1,-1,-1,0] in H01 vs [1,-2,-1,0] in H05)

## Valve V2 (B and C)
- **HIGH (B > C):** [-1, +1, -1, 0] (confirmed by H01, H05, H06, H12, H14, H18)
- **LOW (B < C):** [0, -1, 0, 0] (confirmed by H09, H12, H13, H16)
- **EQUAL (B = C):** [-1, -1, 0, 0] (confirmed by H02, H12, H13, H16)

## Valve V3 (C and D)
- **HIGH (C > D):** [-1, 0, 0, -1] (confirmed by H12, H14)
- **LOW (C < D):** [0, 0, -1, +1] (confirmed by H01, H03, H05, H08, H09, H12, H14)
- **EQUAL (C = D):** [1, 0, 0, 0] (confirmed by H03, H12, H13)

## General rules
- All deltas apply to all four tanks simultaneously in [A, B, C, D] order.
- Resulting levels are clamped to 0 if negative.
- Unresolved cases (e.g., V1 EQUAL, V2 HIGH in H04) are explicitly marked.

