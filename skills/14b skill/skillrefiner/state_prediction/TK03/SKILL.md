---
name: tk03-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Valve-specific delta rules by comparison case
**V1 (A/B)**
- HIGH (A > B): [1,0,0,0] (A+1) 
  *Supported by H01, H02, H03, H04, H05, H07, H08, H17, H18*
- LOW (A < B): [0,+1,0,-1] (B+1, D-1) 
  *Observed in H01, H11, H17, H19*
- EQUAL (A = B): [1,-1,-1,0] (A+1, B-1, C-1) 
  *Confirmed in H09, H12, H13, H18*

**V2 (B/C)**
- HIGH (B > C): [0,0,0,+1] (D+1) 
  *Consistent in H01, H04, H05, H07, H08, H10, H14, H16, H19*
- LOW (B < C): Unresolved (conflicting deltas: [-1,-1,+1,0] in H03, H05, H13 vs [-1,0,+1,0] in H18)
- EQUAL (B = C): [-1,0,-1,0] (A-1, C-1) 
  *Supported by H01, H10, H13, H16, H19 but conflicts with H14's [0,0,-1,0] in some cases*

**V3 (C/D)**
- HIGH (C > D): [0,0,-1,0] (C-1) 
  *Observed in H02, H03, H05, H07, H13, H15, H16, H17*
- LOW (C < D): [-1,+1,+1,0] (A-1, B+1, C+1) 
  *Confirmed in H01, H06, H08, H13, H16, H19*
- EQUAL (C = D): Unresolved (conflicting deltas: [-1,0,-1,0] in H01, H13, H16 vs [0,0,-1,0] in H14, H20)

### Key observations
- V2 EQUAL conflicts: H14 step 6 shows [0,0,-1,0] vs H01/H10/H13/H16 showing [-1,0,-1,0] (H01, H10, H13, H16)
- V3 EQUAL conflicts: H14 step 6 and H20 step 3 show [0,0,-1,0] vs H01/H13/H16 showing [-1,0,-1,0]
- V2 LOW inconsistency: H18 step 2 [-1,-1,+1,0] vs H18 step 4 [-1,0,+1,0]
- V1 rules are consistent across all observed cases
- V3 LOW is consistently [-1,+1,+1,0] in all observed cases
- V2 HIGH is consistently [0,0,0,+1] in all observed cases
- V1 EQUAL is consistently [1,-1,-1,0] in all observed cases
- V3 HIGH is consistently [0,0,-1,0] in all observed cases
- V1 HIGH is consistently [1,0,0,0] in all observed cases
- V3 LOW is consistently [-1,+1,+1,0] in all observed cases
- V2 EQUAL is most consistently [-1,0,-1,0] (used in H01, H10, H13, H16)
- V3 EQUAL is unresolved due to conflicting evidence
- V2 LOW remains unresolved due to conflicting evidence

### Application rules
1. Identify the specified valve (V1/V2/V3)
2. Compare the assigned tanks before opening the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Use the corresponding delta vector for the valve and comparison case
4. Apply changes simultaneously: next_state[i] = max(0, before[i] + delta[i])
5. Unresolved cases must be explicitly marked as such