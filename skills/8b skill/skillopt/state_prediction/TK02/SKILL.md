

## Valve Delta Rules

### Comparison Case Determination
- For V1: Compare A and B
  - HIGH: A > B
  - EQUAL: A == B
  - LOW: A < B
- For V2: Compare B and C
  - HIGH: B > C
  - EQUAL: B == C
  - LOW: B < C
- For V3: Compare C and D
  - HIGH: C > D
  - EQUAL: C == D
  - LOW: C < D

### Delta Application
- Use rules[action][comparison_case] to get delta vector [dA, dB, dC, dD]
- Apply all four changes simultaneously: next_state[i] = max(0, before[i] + delta[i])
- No partial updates or sequential changes allowed

## Valve Delta Vectors
- **V1 HIGH** (A > B): [-1,0,0,1]
- **V1 LOW** (A < B): [1,-1,0,0]
- **V2 HIGH** (B > C): [-1,0,0,0]
- **V2 LOW** (B < C): [0,1,-1,0]
- **V3 HIGH** (C > D): [-1,0,-1,0]
- **V3 LOW** (C < D): [-1,0,-1,1]

## Budget Constraint
Maximum allowed actions = `budget`. Exceeding this results in automatic failure.

**Rule**: count(valve_actions) ≤ budget
