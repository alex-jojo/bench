

**Valve Delta Rules**

**V1 (A vs B)**
- HIGH (A > B): [0, +1, +1, 0]
- EQUAL (A = B): [+1, -1, -1, 0]
- LOW (A < B): [0, -1, 0, +1]

**V2 (B vs C)**
- HIGH (B > C): [-1, +1, -1, 0]
- EQUAL (B = C): [-1, -1, 0, 0]
- LOW (B < C): [0, -1, 0, 0]

**V3 (C vs D)**
- HIGH (C > D): [-1, 0, 0, -1]
- LOW (C < D): [-1, 0, -1, +1]
- EQUAL (C = D): [0, 0, 0, 0]

**State Transition Logic**
1. For each action, determine valve and comparison case (HIGH/EQUAL/LOW) based on current state.
2. Apply fixed delta vector from rule table for that valve and case.
3. Update all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i]).
4. Clamp negative values to 0 after all updates.

**Dependency Check**
- Valve deltas depend on comparison case of assigned tanks (V1: A-B, V2: B-C, V3: C-D).
- Only the specified valve opens; other valves remain inactive.
- Deltas must be applied to all four tanks simultaneously, not sequentially.
