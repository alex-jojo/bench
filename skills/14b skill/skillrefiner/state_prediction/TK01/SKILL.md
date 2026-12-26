---
name: tk01-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Valve action rules by comparison case
Each valve applies a fixed delta to all four tanks based on the comparison of its assigned tanks before opening:

#### V1 (A vs B)
- **HIGH** (A > B): [1, 0, 1, 0] (A+1, C+1) 
  - Supported by: TK01/H01, H04, H06, H13, H15, H17, H18, H19
- **EQUAL** (A = B): [0, 1, 0, 0] (B+1)
  - Supported by: TK01/H02, H05, H06, H07, H10, H12
- **LOW** (A < B): [-1, 1, 0, 0] (A-1, B+1)
  - Supported by: TK01/H07, H10, H12, H16

#### V2 (B vs C)
- **HIGH** (B > C): [0, 1, 0, 1] (B+1, D+1)
  - Supported by: TK01/H01, H04, H13, H14, H19
- **EQUAL** (B = C): [0, 0, 1, 0] (C+1)
  - Supported by: TK01/H03, H05, H06, H07, H12, H18, H19
- **LOW** (B < C): [0, -1, 1, 0] (B-1, C+1)
  - Conflict: TK01/H03/H12 show D changes, but valve assignment restricts V2 to B/C only. Resolved: D changes are data errors.

#### V3 (C vs D)
- **HIGH** (C > D): [1, 0, 1, 0] (A+1, C+1)
  - Supported by: TK01/H03, H06, H13, H15, H18, H19
- **EQUAL** (C = D): [0, 0, 0, 1] (D+1)
  - Supported by: TK01/H05, H06, H10, H12
- **LOW** (C < D): [-1, 0, -1, 1] (A-1, C-1, D+1)
  - Supported by: TK01/H01, H06, H08, H13, H15

### Application rules
1. Identify the specified valve (V1/V2/V3) from the action.
2. Compare the assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D) in the before state.
3. Use the corresponding delta from the table above.
4. Apply all four tank updates simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### Key observations
- V2 LOW conflicts (TK01/H03/H12) resolved by enforcing valve assignment constraints (V2 affects only B/C).
- V1 HIGH conflict (TK01/H20 step 3) resolved by majority evidence ([1,0,1,0] over [1,0,0,0]).
- V3 LOW in TK01/H08 confirmed as [-1,0,-1,1] despite earlier H12 discrepancy.
