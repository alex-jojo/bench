---
name: tk08-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Valve-specific delta rules
#### V1 (A-B)
- **LOW (A < B):** [0, -1, 0, +1] (Confirmed in H01, H12, H13, H14, H15, H17, H18, H19, H20)
- **EQUAL (A = B):** [1, -1, -1, 0] (Confirmed in H01, H15, H17; conflicting [1,-1,0,0] in H18)
- **HIGH (A > B):** [0, +1, 0, 0] (Confirmed in H01, H15, H17, H18, H19, H20)

#### V2 (B-C)
- **EQUAL (B = C):** [-1, -1, 0, 0] (Confirmed in H02, H03, H10, H16, H17, H18)
- **HIGH (B > C):** [-1, +1, -1, 0] (Confirmed in H01, H14, H15, H17, H18, H19, H20; H07 step 5 had no effect due to clamping)
- **LOW (B < C):** [0, -1, 0, 0] (Confirmed in H03, H10, H14, H16, H17, H18, H19, H20)

#### V3 (C-D)
- **EQUAL (C = D):** [1, 0, 0, 0] (Confirmed in H03, H12, H13)
- **LOW (C < D):** [-1, 0, -1, +1] (Confirmed in H03, H14, H15, H17, H18, H19, H20)
- **HIGH (C > D):** [-1, 0, 0, -1] (Confirmed in H02, H07, H12, H17; H12 step 4 used EQUAL rule)

### Application rules
1. Identify the specified valve (V1, V2, V3).
2. Compare the pre-action state to determine the case (HIGH, EQUAL, LOW).
3. Apply the corresponding delta vector from the above rules.
4. Clamp any negative tank levels to 0 after applying deltas.

### Key observations
- **V1 EQUAL** has conflicting deltas in H18 ([1,-1,0,0]) vs H01/H15 ([1,-1,-1,0]); unresolved.
- **V2 HIGH** in H07 step 5 had no effect despite B > C, possibly due to clamping.
- **V3 EQUAL** in H12 step 4 used [1,0,0,0], but no other EQUAL cases for V3 were observed.
- **V1 LOW** in H11 step 4 applied [0,-1,0,0], contradicting the majority [0,-1,0,+1]; likely an error.
- **V3 HIGH** in H12 step 4 used EQUAL rule, not HIGH; no direct evidence for V3 HIGH except H02/H07/H12/H17.
