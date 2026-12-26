

## Valve Rule Table

Each valve has a fixed four-tank change vector for each comparison case:

### V1 (A vs B)
- **HIGH (A > B):** [1, -1, 0, 0] (A+1, B-1)
- **EQUAL (A = B):** [0, 0, 0, 0]
- **LOW (A < B):** [-1, 1, 0, 0] (A-1, B+1)

### V2 (B vs C)
- **HIGH (B > C):** [1, -1, 1, 0] (A+1, B-1, C+1)
- **EQUAL (B = C):** [0, 1, 1, 0] (B+1, C+1)
- **LOW (B < C):** [0, -1, -1, 0] (B-1, C-1)

### V3 (C vs D)
- **HIGH (C > D):** [0, 0, 1, -1] (C+1, D-1)
- **EQUAL (C = D):** [0, 0, 0, 0]
- **LOW (C < D):** [0, 0, -1, 1] (C-1, D+1)

## State Transition Rules

1. **Valve Identification** determines which tanks are compared:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. **Comparison Case** is determined from original levels:
   - HIGH (left > right)
   - EQUAL (left = right)
   - LOW (left < right)
3. **Delta Vector Selection** uses the rule table above
4. **Simultaneous Update** applies all deltas:
   `next_state[i] = max(0, before[i] + delta[i])`
5. **Zero Clamping** ensures no negative values

## Dependency Constraints

- Valve action must be identified before comparison case determination
- Delta vectors depend on both valve type and comparison case
- All four tank updates must be calculated before clamping
- Zero clamping applies only to final state after all deltas are applied
