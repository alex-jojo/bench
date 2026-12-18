---
name: tk01-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A-B)
- **HIGH (A > B):** [1, 0, 1, 0] (confirmed by H01, H02, H13, H16)
- **EQUAL (A = B):** [0, +1, 0, 0] (confirmed by H02, H05, H06)
- **LOW (A < B):** [-1, +1, 0, 0] (confirmed by H06, H12)

## Valve V2 (B-C)
- **HIGH (B > C):** [0, +1, 0, +1] (confirmed by H14, H18)
- **EQUAL (B = C):** [0, 0, +1, 0] (confirmed by H06, H12)
- **LOW (B < C):** [0, -1, +1, -1] (confirmed by H02, H06, H14)

## Valve V3 (C-D)
- **HIGH (C > D):** [1, 0, 1, 0] (confirmed by H01, H02, H13)
- **EQUAL (C = D):** [0, 0, 0, +1] (confirmed by H06, H09, H10)
- **LOW (C < D):** [-1, 0, -1, +1] (confirmed by H09, H11, H14)

## Unresolved cases
- No unresolved cases after resolving conflicts via H14, H18, and H06.

## Application
1. Identify the action valve (V1/V2/V3).
2. Compare connected tanks (A-B for V1, B-C for V2, C-D for V3) to determine case (HIGH/EQUAL/LOW).
3. Apply delta vector for the valve and case to all four tanks: next_state[i] = max(0, before[i] + delta[i]).

