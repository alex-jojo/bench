## Transition rules

For each valve action, compare the connected tanks (A/B for V1, B/C for V2, C/D for V3) to determine HIGH, EQUAL, or LOW. Apply these deterministic adjustments:

- **V1 (A/B comparison)**:
  - HIGH (A > B): [A+1, C+1]
  - EQUAL (A = B): [B+1]
  - LOW (A < B): [A-1, B+1]

- **V2 (B/C comparison)**:
  - HIGH (B > C): [B+1, D+1]
  - EQUAL (B = C): [C+1]
  - LOW (B < C): [B-1, C+1, D-1]

- **V3 (C/D comparison)**:
  - HIGH (C > D): [A+1, C+1]
  - EQUAL (C = D): [D+1]
  - LOW (C < D): [A-1, C-1, D+1]

All changes occur simultaneously. If any tank level would drop below zero, set it to zero.