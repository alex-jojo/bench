

```markdown
# Water Valve Delta Skill

## Supported Rules
- **V1 (A & B)**:
  - **HIGH (A > B)**: Δ = [-1, +1, 0, +1]
  - **LOW (A < B)**: Δ = [-1, 0, +1, 0]
  - **EQUAL (A = B)**: Δ = [-1, 0, 0, 0]

- **V2 (B & C)**:
  - **HIGH (B > C)**: Δ = [0, 0, +1, 0]
  - **LOW (B < C)**: Δ = [+1, 0, +1, 0]
  - **EQUAL (B = C)**: Δ = [0, 0, 0, 0]

- **V3 (C & D)**:
  - **LOW (C < D)**: Δ = [0, -1, +1, +1]
  - **HIGH (C > D)**: Δ = [0, +1, -1, 0]
  - **EQUAL (C = D)**: Δ = [0, 0, 0, 0]

## Applicability
- **Comparison Case**: Determined by the left tank's level relative to the right tank (A vs B for V1, B vs C for V2, C vs D for V3).
- **Delta Vector**: Applied to all four tanks simultaneously, with non-connected tanks receiving 0 unless specified in the rules.

## Unresolved Cases
- **V3 HIGH (C > D)**: Limited examples (e.g., H02 step 1) suggest Δ = [0, +1, -1, 0], but requires further validation.
- **V2 EQUAL**: Some steps (e.g., H09 step 1) show non-zero deltas for C, indicating potential rule exceptions.

## Evidence
- **H01 (V2 HIGH)**: [0, 0, +1, 0] applied to [5,4,3,7] → [5,4,4,7].
- **H02 (V3 LOW)**: [0, -1, +1, +1] applied to [6,4,2,4] → [6,3,3,5].
- **H05 (V1 HIGH)**: [-1, +1, 0, +1] applied to [5,2,2,10] → [4,3,2,11].
```