

## Valve Delta Rules

### V1
- **HIGH** (A > B): [-1, +1, 0, 0]
- **LOW** (A < B): [-1, 0, +1, 0]
- **EQUAL** (A == B): [0, 0, 0, 0]

### V2
- **HIGH** (B > C): [0, -1, +1, 0]
- **LOW** (B < C): [0, 0, +1, 0]
- **EQUAL** (B == C): [0, 0, 0, 0]

### V3
- **HIGH** (C > D): [0, 0, -1, +1]
- **LOW** (C < D): [0, -1, +1, +1]
- **EQUAL** (C == D): [0, 0, 0, +1]

## Comparison Logic
- **HIGH**: Left > Right (e.g. A > B)
- **EQUAL**: Left == Right
- **LOW**: Left < Right
- Apply delta vectors simultaneously to all four tanks, clamping to 0 for negative values

## Clamp Rule
After applying deltas, set all tank levels to max(0, value)

## State Transitions
For all i in [A, B, C, D], next_state[i] = max(0, before[i] + delta[i]) using the identified delta vector for the valve and comparison_case.
