---
name: tk05-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 deltas
- **HIGH (A > B)**: [-1, +1, 0, +1] (confirmed by TK05/H05, H09, H15)
- **LOW (A < B)**: [-1, 0, +1, 0] (confirmed by TK05/H05, H09, H12)
- **EQUAL (A = B)**: [-1, 0, 0, 0] (confirmed by TK05/H01, H12)

## Valve V2 deltas
- **HIGH (B > C)**: [0, 0, +1, 0] (confirmed by TK05/H01, H04, H15)
- **LOW (B < C)**: [0, +1, +1, 0] (confirmed by TK05/H11, H15, H17)
- **EQUAL (B = C)**: [-1, 0, +1, -1] (confirmed by TK05/H02, H04, H06, H09)

## Valve V3 deltas
- **HIGH (C > D)**: [0, -1, 0, -1] (confirmed by TK05/H02, H18, H20)
- **LOW (C < D)**: [0, 0, +1, +1] (confirmed by TK05/H03, H10, H15, H17)
- **EQUAL (C = D)**: [0, 0, 0, +1] (confirmed by TK05/H02, H10, H11)

## Application rules
1. Compare the specified valve's connected tanks (e.g., B vs C for V2) to determine the comparison_case.
2. Apply the delta vector for the valve and comparison_case to all four tanks simultaneously.
3. Clamp all tank levels to ≥0 after applying deltas.

## Key observations
- **V3 LOW case**: Conflicting deltas in TK05/H02 ([0,-1,+1,+1]) vs majority traces ([0,0,+1,+1]) resolved by prioritizing consistent patterns from H03, H10, H15, H17.
- **V2 LOW case**: Conflicts in TK05/H03 ([0,+1,+1,0]) vs H04 ([0,0,+1,0]) resolved by aligning with H11, H15, H17's [0,+1,+1,0].
- **V3 HIGH case**: TK05/H18's [0,-1,0,-1] (B/D changes) overrides initial assumption of only connected tanks being affected.
- **V1 HIGH case**: TK05/H01's [ -1, +1, 0, 0 ] (no D change) conflicts with H05/H09's [ -1, +1, 0, +1 ] (D change); resolved by prioritizing H05/H09's consistent pattern.

