## Transition rules

Define explicit four-tank change rules for each valve and comparison state:

**V1 (A/B):**
- HIGH (A > B): [A-1, B+1, C0, D0]
- EQUAL (A = B): [A-1, B0, C0, D0]
- LOW (A < B): [A0, B+1, C+1, D0]

**V2 (B/C):**
- HIGH (B > C): [A0, B-1, C0, D0]
- EQUAL (B = C): [A-1, B0, C+1, D0]
- LOW (B < C): [A+1, B0, C+1, D0]

**V3 (C/D):**
- HIGH (C > D): [A0, B0, C-1, D+1]
- EQUAL (C = D): [A0, B0, C0, D+1]
- LOW (C < D): [A0, B-1, C+1, D+1]

**Constraints:**
- Only the assigned tank pair (V1:A/B, V2:B/C, V3:C/D) may change during activation.
- All changes occur simultaneously; negative levels are clamped to 0.
- Explicit rules must be defined for all (valve, comparison) state pairs before application.