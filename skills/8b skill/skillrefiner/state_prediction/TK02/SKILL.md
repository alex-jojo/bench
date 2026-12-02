## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Valve actions depend on the comparison between its directly connected tanks (e.g., V1 compares A and B). Each comparison state (HIGH/EQUAL/LOW) triggers consistent, predefined tank-level changes **only for the tanks directly connected to the valve** (V1: A/B, V2: B/C, V3: C/D). Non-connected tanks remain unchanged. Opening a valve applies tank-level deltas based on the comparison between its connected tanks, with predefined changes for HIGH/EQUAL/LOW states:

- **V1 (A/B):**
  - LOW (A < B): A+1, B 0
  - EQUAL (A = B): A+1, B 0
  - HIGH (A > B): B+1, A 0

- **V2 (B/C):**
  - LOW (B < C): B+1, C 0
  - EQUAL (B = C): B 0, C 0
  - HIGH (B > C): C+1, B 0

- **V3 (C/D):**
  - LOW (C < D): C+1, D 0
  - EQUAL (C = D): C 0, D 0
  - HIGH (C > D): D+1, C 0

All changes happen simultaneously. If a resulting level is below zero, set it to zero.