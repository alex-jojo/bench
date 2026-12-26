

**Valve-Specific Delta Application**
- V1 deltas must only affect tanks A and B
- V2 deltas must only affect tanks B and C
- V3 deltas must only affect tanks C and D

**Comparison Case Determination**
1. For V1: Compare A (left) vs B (right)
2. For V2: Compare B (left) vs C (right)
3. For V3: Compare C (left) vs D (right)

**Delta Vector Constraints**
- Delta vectors must be retrieved from rules[action][comparison_case]
- Only the tanks assigned to the valve may change (see above)
- All tank values must be clamped to ≥0 after application

### Valve Delta Rules
- **V1**:
  - EQUAL → [1, 1, 0, 0]
  - LOW → [0, 0, 0, 0] (Inconsistent data; requires further observation)
- **V2**:
  - EQUAL → [0, 0, 0, 0] (No valid evidence)
  - HIGH → [0, 0, -1, 0]
  - LOW → [0, +1, -1, 0]
- **V3**:
  - EQUAL → [0, 0, 1, 1]
  - HIGH → [0, 0, 0, 1]
  - LOW → [0, 0, -1, 0]

### State Transition Rules

1. For the specified valve, compare its assigned tanks using the **before** state:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
2. Determine the comparison case (HIGH, EQUAL, LOW) based on the comparison.
3. Apply the fixed delta vector for that valve and case to all four tanks simultaneously:
   - next_state[i] = max(0, before[i] + delta[i])
4. Clamp negative values to 0 as per task rules.
