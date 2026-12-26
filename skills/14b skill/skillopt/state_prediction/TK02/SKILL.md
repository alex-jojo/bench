

**Valve Delta Rules (Final Consolidated)**

**V1**:
- HIGH (A > B): `[-1, 0, -1, +1]` (H15/H19)
- EQUAL (A == B): `[+1, 0, 0, -1]` (H17)
- LOW (A < B): `[+1, 0, 0, 0]` (H15)

**V2**:
- HIGH (B > C): `[0, -1, -1, 0]` (H13)
- EQUAL (B == C): `[0, 0, +1, -1]` (H14)
- LOW (B < C): `[0, +1, 0, +1]` (H16)

**V3**:
- HIGH (C > D): `[0, 0, +1, 0]` (H19)
- EQUAL (C == D): `[-1, -1, +1, -1]` (H17)
- LOW (C < D): `[-1, 0, -1, 0]` (H16)

**Core Constraints**:
1. Fixed deltas per valve-comparison_case pair
2. Simultaneous updates with zero clamping: `next_state[i] = max(0, before[i] + delta[i])`
3. Comparison_case determined from original before state
