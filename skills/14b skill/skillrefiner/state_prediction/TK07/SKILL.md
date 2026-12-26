---
name: tk07-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Valve-specific delta rules (confirmed cases)

#### V1 (A-B)
- **HIGH** (A > B): [0,-1,+1,0] (H01, H04, H06, H09, H11, H15, H17, H20)
- **LOW** (A < B): [0,-1,0,0] (H01, H02, H03, H07, H09, H11, H15, H16, H18, H19, H20)
- **EQUAL** (A = B): [1,1,0,-1] (H01, H05, H12, H18) *unresolved: conflicting deltas observed in H19*

#### V2 (B-C)
- **HIGH** (B > C): [0,0,-1,0] (H02, H03, H04, H06, H07, H12, H16, H17, H20)
- **LOW** (B < C): [-1,+1,-1,0] (H01, H04, H07, H09, H11, H12, H15, H16, H18, H19, H20)
- **EQUAL** (B = C): [-1,0,0,+1] (H01, H06, H12, H18) *unresolved: H17 shows no change when B=C=7*

#### V3 (C-D)
- **HIGH** (C > D): [1,-1,+1,0] (H04, H10, H11, H15, H17, H19, H20)
- **LOW** (C < D): [0,-1,0,0] (H01, H02, H03, H05, H06, H07, H09, H10, H12, H13, H14, H18, H19, H20)
- **EQUAL** (C = D): [0,+1,+1,0] (H01, H08, H10, H12, H13, H18) *unresolved: H19 shows conflicting [1,-1,+1,0] when C=D=5*

### Key observations
- **V2 HIGH exception**: H07 (B=4 > C=3) shows no change instead of expected [0,0,-1,0] (before [0,4,3,6] → after [0,4,3,6])
- **V1 EQUAL conflict**: H19 (A=10 = B=10) applies [1,1,0,-1] but later steps show [0,-1,+1,0] when A=B=12
- **V3 EQUAL conflict**: H19 (C=5 = D=5) applies [1,-1,+1,0] instead of expected [0,+1,+1,0] in step 5
- **V2 EQUAL no-op**: H17 (B=7 = C=7) applies [0,0,0,0] instead of expected [-1,0,0,+1]

### Application rules
1. Identify the specified valve (V1/V2/V3)
2. Compare relevant tanks (A-B for V1, B-C for V2, C-D for V3)
3. Use delta from confirmed rules above
4. Apply changes simultaneously: next_state[i] = max(0, before[i] + delta[i])
5. Unresolved cases use last-observed behavior (e.g., V1 EQUAL uses [1,1,0,-1])
