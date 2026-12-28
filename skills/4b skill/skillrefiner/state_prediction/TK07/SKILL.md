---
name: tk07-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve Rules
### V1
- HIGH (A > B): [0, -1, 0, 0] (TK07/H01, H04, H09)
- EQUAL (A = B): [+1, +1, 0, -1] (TK07/H01)
- LOW (A < B): [0, -1, 0, 0] (TK07/H03, H04)

### V2
- HIGH (B > C): [0, 0, -1, 0] (TK07/H02, H05, H08)
- EQUAL (B = C): [-1, 0, 0, +1] (TK07/H01, H09)
- LOW (B < C): [-1, +1, -1, 0] (TK07/H04, H07, H15) [conflict in TK07/H07 step 5]

### V3
- LOW (C < D): [0, -1, 0, 0] (TK07/H01, H03, H06)
- EQUAL (C = D): [0, 0, +1, 0] (TK07/H10 step 3) [overrides TK07/H02]
- HIGH (C > D): [1, -1, +1, 0] (TK07/H17/H18) [conflict with TK07/H11 step 3]

## Key Observations
- V3 HIGH (C > D) delta conflicts between [1,-1,+1,0] (TK07/H17/H18) and [0,0,0,0] (TK07/H11)
- V2 LOW (B < C) delta conflicts between [-1,+1,-1,0] (TK07/H04) and [0,+1,-1,0] (TK07/H07 step 5)
- V3 EQUAL (C = D) delta resolved to [0,0,+1,0] per TK07/H10 step 3 (V3 affects only C/D)
- V1 HIGH (A > B) delta consistently [0,-1,0,0] (TK07/H04, H09)
- V3 HIGH (C > D) delta [1,-1,+1,0] per TK07/H17/H18 (conflict with TK07/H11)

## Transition Logic
1. Identify valve (V1/V2/V3)
2. Compare tanks for valve's assigned pairs:
   - V1: A/B
   - V2: B/C
   - V3: C/D
3. Apply delta based on comparison case (HIGH/EQUAL/LOW)
4. Update all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])
