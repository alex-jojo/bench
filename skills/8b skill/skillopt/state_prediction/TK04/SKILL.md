

## Valve Delta Rules

### V1 (A vs B)
- **HIGH** (A > B): [0, -1, 0, 0]
- **EQUAL** (A == B): [0, +1, 0, 0]
- **LOW** (A < B): [0, +1, 0, 0]

### V2 (B vs C)
- **HIGH** (B > C): [0, -1, +1, 0]
- **EQUAL** (B == C): [0, +1, +1, 0]
- **LOW** (B < C): [0, 0, +1, 0]

### V3 (C vs D)
- **HIGH** (C > D): [0, 0, -1, +1]
- **EQUAL** (C == D): [0, 0, 0, 0]
- **LOW** (C < D): [0, 0, +1, +1]

## Delta Application
After identifying delta vector, compute next_state[i] = max(0, before[i] + delta[i]) for all i in [A, B, C, D]
