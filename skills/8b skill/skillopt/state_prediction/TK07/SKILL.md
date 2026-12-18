

## Valve Comparison Rules
- V1 (A-B): Compare tanks 1 and 2
- V2 (B-C): Compare tanks 2 and 3
- V3 (C-D): Compare tanks 3 and 4

## Delta Application Rules
- For each valve action: 
  1. Use rules[action][comparison_case] to get [dA, dB, dC, dD] 
  2. Apply delta: next_state[i] = max(0, before[i] + delta[i]) 
  3. All four tanks updated simultaneously

## Valve Delta Rules
- **V1 (A/B)**: 
  - HIGH (A > B): [0, -1, +1, 0]
  - EQUAL (A == B): [1, 1, 0, -1]
  - LOW (A < B): [0, 1, 0, -1]
- **V2 (B/C)**: 
  - HIGH (B > C): [0, 0, -1, 0]
  - EQUAL (B == C): [0, -1, -1, 1]
  - LOW (B < C): [0, -1, 0, 0]
- **V3 (C/D)**: 
  - HIGH (C > D): [0, 0, 0, -1]
  - EQUAL (C == D): [0, +1, +1, 0]
  - LOW (C < D): [0, -1, 0, 0]

## Comparison Case Determination
- For V1, compare A and B (left > right = HIGH, equal = EQUAL, left < right = LOW)
- For V2, compare B and C (left > right = HIGH, equal = EQUAL, left < right = LOW)
- For V3, compare C and D (left > right = HIGH, equal = EQUAL, left < right = LOW)

## State Update Rules
- Apply delta to all four tanks simultaneously
- Set any tank level below zero to zero
- Use next_state[i] = max(0, before[i] + delta[i]) for i in [A,B,C,D]
