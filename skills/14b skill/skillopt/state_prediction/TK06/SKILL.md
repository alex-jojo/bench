

**Valve Delta Rules**

Each valve has fixed delta vectors for three comparison cases:

- **V1 (A-B):**
  - HIGH (A > B): [1, 0, -1, 1]
  - EQUAL (A = B): [0, -1, -1, 0] (contradicted in H10 vs H03)
  - LOW (A < B): [-1, 0, 0, 0]

- **V2 (B-C):**
  - HIGH (B > C): [0, 0, 1, -1]
  - EQUAL (B = C): [1, 0, 0, 0]
  - LOW (B < C): [1, 0, -1, -1] (success group overrides failure group)

- **V3 (C-D):**
  - HIGH (C > D): [0, 1, -1, 1]
  - EQUAL (C = D): [1, 0, 0, 0]
  - LOW (C < D): [0, 1, 0, -1]

**State Update Protocol**

1. Calculate delta = rules[valve][comparison_case]
2. Apply to all four tanks: next[i] = before[i] + delta[i]
3. Clamp negative values to zero: next[i] = max(0, next[i])
4. All four tanks must be updated simultaneously based on original before state

**Comparison Case Determination**

For each valve, compare assigned tanks before applying delta:
- V1: Compare A vs B
- V2: Compare B vs C
- V3: Compare C vs D

Use:
- HIGH if left > right
- EQUAL if equal
- LOW if left < right

**Validation Constraints**

- Delta vectors must be [-1, 0, +1] for all four tanks
- Zero clamping must occur before returning final state
- Comparison case must be determined from original before state, not intermediate states
