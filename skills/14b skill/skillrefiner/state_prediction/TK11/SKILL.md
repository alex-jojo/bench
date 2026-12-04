## Transition rules

Infer how the requested action changes the pre-action state by comparing the assigned tanks for the valve. Apply explicit rules for each comparison case (HIGH, EQUAL, LOW) and strictly limit modifications to the valve's assigned tanks:

- **V1 (A/B):**
  - HIGH (A > B): B+1
  - EQUAL (A == B): A-1/B+1
  - LOW (A < B): A+1/B-1

- **V2 (B/C):**
  - HIGH (B > C): D-1
  - EQUAL (B == C): No change
  - LOW (B < C): B-1/D+1

- **V3 (C/D):**
  - HIGH (C > D): B-1/C-1
  - EQUAL (C == D): B-1/C+1/D-1
  - LOW (C < D): B+1

All changes occur simultaneously. If a level would drop below zero, set it to zero. Only modify tanks explicitly assigned to the valve (V1=A/B, V2=B/C, V3=C/D). Reject any observed effects violating these boundaries.