---
name: tk03-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1
- **HIGH (A > B):** [1, 0, 0, 0] (TK03/H02, H05, H09)
- **EQUAL (A = B):** [1, -1, -1, 0] (TK03/H12)
- **LOW (A < B):** [0, 1, 0, 0] (TK03/H14)

## Valve V2
- **LOW (B < C):** [-1, 1, 0, 0] (TK03/H03, H05, H06)
- **EQUAL (B = C):** [0, 0, -1, 0] (TK03/H02, H05, H15)
- **HIGH (B > C):** [0, 0, 0, 1] (TK03/H15) **[Invalid: changes D, not part of V2's tanks]**

## Valve V3
- **EQUAL (C = D):** [0, 0, -1, 0] (TK03/H01, H02, H06)
- **LOW (C < D):** [0, 0, 1, 0] (TK03/H04, H05, H06) **[Conflicting [0,0,-1,-1] in TK03/H20 step 5]**
- **HIGH (C > D):** [0, 0, -1, 0] (TK03/H03, H05, H06)

## Key Observations
- **TK03/H20 step 5:** V3 LOW has conflicting deltas [0,0,-1,-1] vs. [0,0,1,0]
- **TK03/H17 step 2:** V2 HIGH delta [0,0,0,1] invalid (changes D)
- **TK03/H14 step 5:** V3 LOW delta [0, +2, +1, 0] conflicts with [0,0,1,0] but step 6 shows no change

## Notes
- V2 HIGH case is invalid as it alters D, not part of V2's assigned tanks (B and C)
- V3 LOW case is unresolved due to conflicting deltas in TK03/H20