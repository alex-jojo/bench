

## Valve Delta Rules
- **V1 HIGH (A > B)**: [A-1, B, C+1, D-1]
- **V1 EQUAL (A = B)**: [A-1, B, C, D]
- **V1 LOW (A < B)**: [A-1, B, C+1, D]
- **V2 HIGH (B > C)**: [A, B-1, C+1, D]
- **V2 EQUAL (B = C)**: [A, B, C, D]
- **V2 LOW (B < C)**: [A, B+1, C-1, D]
- **V3 HIGH (C > D)**: [A, B, C-1, D]
- **V3 EQUAL (C = D)**: [A, B, C, D]
- **V3 LOW (C < D)**: [A, B+1, C-1, D]

## Comparison Logic
- Compare left tank (assigned to valve) vs right tank (assigned to valve)
- HIGH: left > right
- EQUAL: left == right
- LOW: left < right

## Valve Assignment
- V1 affects tanks A and B
- V2 affects tanks B and C
- V3 affects tanks C and D

## Clamp Rule
After applying delta, set all tank levels to max(0, level) to prevent negative values.
