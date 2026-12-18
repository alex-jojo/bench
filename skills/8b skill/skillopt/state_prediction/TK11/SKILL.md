

## Valve Delta Rules

- **V1 (A & B):**
  - HIGH (A > B): [0, +1, 0, 0]
  - EQUAL (A == B): [0, 0, 0, 0]
  - LOW (A < B): [0, -1, 0, 0]

- **V2 (B & C):**
  - HIGH (B > C): [0, 0, 0, -1]
  - EQUAL (B == C): [0, 0, 0, 0]
  - LOW (B < C): [0, -1, 0, +1]

- **V3 (C & D):**
  - HIGH (C > D): [0, 0, -1, -1]
  - EQUAL (C == D): [0, 0, 0, 0]
  - LOW (C < D): [0, 0, +1, +1]

## State Transition Rules

1. Only the specified valve opens; others remain inactive.
2. Comparison case determined by the valve's assigned tanks before operation.
3. Delta applied **only to the two tanks the valve affects**, not all four.
4. Clamp all tank levels to zero post-update.
