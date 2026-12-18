

## Valve Delta Rules

### V1 (A vs B)
- **HIGH** (A > B): [1, 0, 1, 0]
- **EQUAL** (A == B): [0, +1, 0, 0]
- **LOW** (A < B): [-1, +1, -1, 0]

### V2 (B vs C)
- **HIGH** (B > C): [0, -1, +1, 0]
- **EQUAL** (B == C): [0, 1, 1, 0]
- **LOW** (B < C): [0, -1, 1, -1]

### V3 (C vs D)
- **HIGH** (C > D): [0, 0, 0, 1]
- **EQUAL** (C == D): [0, 0, 0, 1]
- **LOW** (C < D): [-1, 0, -1, 1]

### Comparison Logic
For valve X affecting tanks Y & Z: compare Y and Z levels. Use HIGH if Y>Z, EQUAL if Y=Z, LOW if Y<Z. Apply delta vector to all four tanks simultaneously with max(0, level + delta).

## Clamping Rule
After applying deltas, set all tank levels to max(0, calculated value) to ensure non-negative results.
