

## Valve Comparison Case Determination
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

## Valve Delta Rules

- **V1 (A & B)**:
  - HIGH (A > B): [0, +1, 0, 0] (H09 step 4)
  - EQUAL (A = B): [1, -1, -1, 0] (H01 step 1)
  - LOW (A < B): [0, -1, 0, +1] (H01 step 1)

- **V2 (B & C)**:
  - HIGH (B > C): [-1, +1, -1, 0] (H01 step 1)
  - EQUAL (B = C): [-1, -1, 0, 0] (H02 step 1)
  - LOW (B < C): [0, -1, 0, 0] (H09 step 1)

- **V3 (C & D)**:
  - HIGH (C > D): [-1, 0, 0, -1] (H02 step 3)
  - EQUAL (C = D): [0, 0, 0, 0] (H06 step 1)
  - LOW (C < D): [-1, 0, -1, +1] (H07 step 2)

## Delta Application
Apply delta vector to all four tanks simultaneously. Clamp negative values to zero (e.g., H09 step 7 clamps A to 0).

## State Transition Constraints
- Each valve opens exactly once per action
- Other valves remain inactive
- All tank changes occur in parallel
- No partial state updates allowed
