---
name: tk06-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve-specific rules with observed deltas

#### V1 (A-B)
- **LOW (A < B):** [-1,0,0,0] (A-1, others unchanged) 
  *Key observations: TK06/H11 step 3, H12 step 5, H13 step 1, H14 steps 1-5, H15 step 5, H17 step 2, H18 step 4*
- **EQUAL (A = B):** [0,-1,-1,0] (B-1, C-1, others unchanged)
  *Key observations: TK06/H06 step 1, H07 step 1, H10 step 4, H12 step 2, H13 step 3, H19 step 2*
- **HIGH (A > B):** [1,0,-1,1] (A+1, C-1, D+1) 
  *Key observations: TK06/H11 step 4, H13 step 2, H14 step 7, H15 step 1, H18 steps 1-2, H19 step 4*
- **Unresolved:** No consistent evidence for V1 HIGH in H03/H04 (conflicting deltas)

#### V2 (B-C)
- **LOW (B < C):** [+1,0,-1,-1] (A+1, C-1, D-1)
  *Key observations: TK06/H12 step 3, H13 step 1, H14 steps 2-4, H15 step 3, H17 steps 3-5, H18 steps 2-5*
- **EQUAL (B = C):** [1,0,0,0] (A+1, others unchanged) 
  *Key observations: TK06/H06 step 3, H07 step 2, H12 steps 2-4, H13 step 3, H19 step 7*
- **HIGH (B > C):** [0,0,+1,-1] (C+1, D-1, others unchanged)
  *Key observations: TK06/H06 step 2, H07 step 5, H11 step 1, H13 step 5, H14 step 7, H15 step 3, H17 steps 3-5, H18 steps 2-5*
- **Unresolved:** V2 EQUAL shows conflicting deltas in H14 step 6 (no change) vs H12/H13 (A+1)

#### V3 (C-D)
- **LOW (C < D):** [0,+1,0,-1] (B+1, D-1, others unchanged)
  *Key observations: TK06/H07 steps 4,6, H12 step 1, H13 step 4, H14 steps 1-3, H15 steps 2, H17 step 1, H18 steps 1,3, H19 step 3*
- **EQUAL (C = D):** [+1,0,0,0] (A+1, others unchanged)
  *Key observations: TK06/H02 steps 2/5, H03 step 1, H10 steps 2/3, H12 step 2, H13 step 3, H19 step 7*
- **HIGH (C > D):** [0,+1,-1,+1] (B+1, C-1, D+1, others unchanged)
  *Key observations: TK06/H13 step 2, H15 step 1, H17 step 3, H19 step 1, H19 step 4*
- **Unresolved:** No consistent evidence for V3 HIGH in H01 (conflicting deltas)

## Application rules
1. Identify the valve (V1/V2/V3) from the action.
2. Compare the relevant tanks (A-B for V1, B-C for V2, C-D for V3) in the before state:
   - HIGH if left > right
   - EQUAL if left = right
   - LOW if left < right
3. Apply the corresponding delta vector from the rules above.
4. Clamp all resulting levels to ≥0 using max(0, value).

## Validation constraints
- All changes must occur simultaneously.
- Unresolved cases (e.g., V1 HIGH, V2 EQUAL) must be explicitly marked as unsupported.