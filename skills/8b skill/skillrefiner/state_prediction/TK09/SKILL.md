---
name: tk09-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A and B)
- **EQUAL (A = B)**: Applies delta [0, 0, 0, 0] (from TK09/H01, H14). 
- **HIGH (A > B)**: Applies delta [0, -1, +1, +1] (TK09/H05, H10). 
- **LOW (A < B)**: Applies delta [0, -1, 0, 0] (TK09/H01, H14). 

## Valve V2 (B and C)
- **EQUAL (B = C)**: Applies delta [-1, 0, +1, 0] (TK09/H01, H06). 
- **LOW (B < C)**: Applies delta [0, 0, 0, +1] (TK09/H01, H05, H16, H19). 
- **HIGH (B > C)**: Applies delta [0, +1, -1, +1] (TK09/H09, H08, H14). 

## Valve V3 (C and D)
- **LOW (C < D)**: Applies delta [-1, 0, 0, +1] (TK09/H01, H09, H10, H11, H16, H18). 
- **EQUAL (C = D)**: Applies delta [-1, -1, +1, 0] (TK09/H02, H07, H20). 
- **HIGH (C > D)**: Applies delta [0, 0, +1, 0] (TK09/H02, H08, H20). 

## Boundary conditions
- All updates are clamped to zero: next_state[i] = max(0, before[i] + delta[i]).
- Changes apply simultaneously to all tanks in [A, B, C, D] order.

## Key observations
- **V1 HIGH**: Confirmed by TK09/H05, H10 (A > B triggers [0, -1, +1, +1]).
- **V2 HIGH**: Validated by TK09/H09, H08, H14 (B > C triggers [0, +1, -1, +1]).
- **V3 EQUAL**: Supported by TK09/H02, H07, H20 (C = D triggers [-1, -1, +1, 0]).
- **V1 LOW**: Resolved via TK09/H14 (A < B triggers [0, -1, 0, 0], overriding conflicting H12).