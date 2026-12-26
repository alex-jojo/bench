

**Valve Comparison Rules**
- V1 compares A vs B (index 0 vs 1)
- V2 compares B vs C (index 1 vs 2)
- V3 compares C vs D (index 2 vs 3)

**Delta Application Constraints**
- V1's delta must only modify A (index 0) and B (index 1)
- V2's delta must only modify B (index 1) and C (index 2)
- V3's delta must only modify C (index 2) and D (index 3)

**State Update Rule**
next_state[i] = max(0, before[i] + delta[i]) where delta[i] is 0 for unconnected tanks

**Comparison Case Determination Rule**
For each valve:
- V1: compare A vs B
- V2: compare B vs C
- V3: compare C vs D
Use HIGH if left > right, EQUAL if equal, LOW if left < right. This determines the correct rule table entry for delta.

**Zero-Cap Rule**
After applying delta, set any negative tank level to zero. This must be done after all four deltas are applied, not individually.

**Valve Rules**

- **V1 (A-B):**
  - HIGH (A > B): [0, -1, -1, 0] (failure group)
  - LOW (A < B): [0, -1, -1, 0] (failure group) vs [0,-1,0,0] (H01), [0,-1,-1,0] (H04), [0,-1,0,+1] (H06) (success group)
  - EQUAL (A == B): [0, 0, -1, 0] (failure group) vs [0,0,0,0] (Patch 3) (success group)

- **V2 (B-C):**
  - EQUAL: [-1, 0, +1, 0] (failure group) vs [A:-1,B:0,C:+1,D:0] (H06) (success group)
  - LOW: [0, 0, +1, +1] (failure group) vs [0,0,0,+1] (H08) (success group)
  - HIGH: [0, +1, -1, 0] (failure group) vs [0,+1,-1,+1] (H03) and [0,0,-1,0] (inferred) (success group)

- **V3 (C-D):**
  - LOW: [0, 0, 0, +1] (failure group) vs [0,0,0,+1] (H01) and [-1,0,0,+1] (H09) (success group)
  - EQUAL: [-1, -1, +1, 0] (H02) (success group)
  - HIGH: [0, 0, +1, 0] (H02) (success group)

*Note: V2's LOW case delta [0,0,+1,+1] affects D (index 3), which conflicts with the constraint that V2 must only modify B/C. This discrepancy is preserved as per observed trajectory data.*
