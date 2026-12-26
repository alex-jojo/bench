

**Rule Table Dependency**
Before applying a delta:
1. Check if a rule table is provided
2. If yes, use delta = rules[valve][comparison_case]
3. If no, reject the action as insufficient information

Example format:
rules = {
  "V1": {
    "HIGH": [0, +1, 0, 0],
    "EQUAL": [0, 0, 0, 0],
    "LOW": [0, -1, 0, 0]
  },
  "V2": {
    "HIGH": [0, 0, 0, -1],
    "EQUAL": [1, -1, 0, 1],
    "LOW": [0, -1, 0, +1]
  },
  "V3": {
    "HIGH": [0, +1, -1, 0],
    "EQUAL": [0, 0, 0, 0],
    "LOW": [0, 0, +1, -1]
  }
}

**Validated Delta Vectors**
1. **V1 (A-B comparison)**
   - HIGH (A > B): [0, +1, 0, 0] (H18 step 6)
   - EQUAL (A = B): [0, 0, 0, 0]
   - LOW (A < B): [0, -1, 0, 0]

2. **V2 (B-C comparison)**
   - HIGH (B > C): [0, 0, 0, -1] (H06/H07)
   - EQUAL (B = C): [1, -1, 0, 1] (H06/H07)
   - LOW (B < C): [0, -1, 0, +1] (H06/H07)

3. **V3 (C-D comparison)**
   - HIGH (C > D): [0, +1, -1, 0] (H09/H02)
   - EQUAL (C = D): [0, 0, 0, 0]
   - LOW (C < D): [0, 0, +1, -1] (H09/H02)

**Comparison Case Rules**
For each valve:
1. Compare assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D)
2. Determine comparison_case as HIGH (left > right), EQUAL, or LOW (left < right)
3. Use this case to index into a valve-specific rule table for delta vectors

**State Update Rules**
After computing delta:
1. Apply all four deltas simultaneously
2. Clamp negative values to 0: next_state[i] = max(0, before[i] + delta[i])
3. Do not apply clamping before simultaneous updates
