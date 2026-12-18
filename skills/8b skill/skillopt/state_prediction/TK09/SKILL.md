

## Valve Delta Rules

### V1 (A/B)
- **HIGH** (A > B): [0, -1, +1, 0]
- **LOW** (A < B): [0, -1, -1, 0]
- **EQUAL**: [0, 0, 0, 0]

### V2 (B/C)
- **HIGH** (B > C): [0, +1, -1, 0]
- **LOW** (B < C): [0, 0, +1, 0]
- **EQUAL** (B = C): [-1, 0, +1, 0]

### V3 (C/D)
- **HIGH** (C > D): [0, 0, +1, 0]
- **LOW** (C < D): [0, 0, 0, +1]
- **EQUAL** (C = D): [-1, -1, +1, 0]

## Valve Delta Application
1. For valve V1 (A-B): compare A and B. Use delta = rules['V1'][comparison_case] for all four tanks [A,B,C,D].
2. For valve V2 (B-C): compare B and C. Use delta = rules['V2'][comparison_case] for all four tanks [A,B,C,D].
3. For valve V3 (C-D): compare C and D. Use delta = rules['V3'][comparison_case] for all four tanks [A,B,C,D].
4. Apply delta[i] = max(0, before[i] + delta[i]) to all four tanks simultaneously.

## Comparison Case Determination
- HIGH: left tank > right tank
- EQUAL: left tank == right tank
- LOW: left tank < right tank
For V1: compare A and B; for V2: compare B and C; for V3: compare C and D.

## State Update Rule
next_state[i] = max(0, before[i] + delta[i]) for all i in [A,B,C,D] after applying delta vector from rules[valve][comparison_case].
