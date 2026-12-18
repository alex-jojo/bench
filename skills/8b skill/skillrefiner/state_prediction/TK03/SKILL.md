---
name: tk03-next-state
description: Predict the complete state after one action using confirmed delta rules for valves under specific comparison cases.
---
# Transition rules

## Valve V1 (A-B)
- **HIGH (A > B)**: Apply delta [1, 0, 0, 0] (confirmed by TK03/H01, TK03/H04, TK03/H07, TK03/H08, TK03/H09)
- **EQUAL (A = B)**: Apply delta [1, -1, -1, 0] (confirmed by TK03/H02, TK03/H09, TK03/H18)
- **LOW (A < B)**: Unresolved (conflicting D changes in TK03/H14, TK03/H17, TK03/H20)

## Valve V2 (B-C)
- **EQUAL (B = C)**: Apply delta [-1, 0, -1, 0] (confirmed by TK03/H01, TK03/H07, TK03/H10, TK03/H19)
- **HIGH (B > C)**: Unresolved (conflicting deltas [0,0,0,+1] in TK03/H01/H04 vs [0,0,0,0] in TK03/H07)
- **LOW (B < C)**: Apply delta [-1, -1, +1, 0] (confirmed by TK03/H13, TK03/H16, TK03/H18, TK03/H20)

## Valve V3 (C-D)
- **EQUAL (C = D)**: Apply delta [-1, 0, -1, 0] (confirmed by TK03/H01, TK03/H04, TK03/H19)
- **HIGH (C > D)**: Unresolved (conflicting deltas [0,0,-1,0] in TK03/H05 vs [0,0,0,0] in TK03/H07)
- **LOW (C < D)**: Apply delta [-1, +1, +1, 0] (confirmed by TK03/H04, TK03/H16, TK03/H19)

## General rules
- All changes apply simultaneously to [A, B, C, D] order.
- Resulting levels below zero are clamped to zero.
- Unresolved cases require additional observations.

