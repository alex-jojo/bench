---
name: tk10-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Valve-specific change vectors
**V1**
- HIGH (A>B): [1,0,-1,1] (supported by H13, H18, H19, H20)
- LOW (A<B): [0,-1,0,1] (supported by H03, H06, H07, H12, H14, H17)
- EQUAL (A=B): Unresolved (no consistent evidence across clusters)

**V2**
- HIGH (B>C): [1,-1,0,-1] (supported by H13, H14, H16, H17, H18)
- EQUAL (B=C): [0,-1,0,1] (supported by H12, H18, H20; conflicts in H15 resolved by H20)
- LOW (B<C): [0,0,0,1] (supported by H03, H06, H07, H12, H17)

**V3**
- HIGH (C>D): [0,1,-1,0] (supported by H14, H16, H19)
- EQUAL (C=D): [1,1,0,-1] (supported by H01, H04, H18)
- LOW (C<D): [0,0,0,-1] (supported by H13, H17, H18, H20)

## Key observations
- V2 EQUAL conflict resolved by H20 (uses [0,-1,0,1] over H15's [0,0,0,1])
- V1 HIGH/Low and V2 HIGH/LOW/Low confirmed across multiple histories (H13, H18, H20)
- V3 HIGH/EQUAL/LOW vectors consistent in H14, H16, H19
- V1 EQUAL and V2 LOW remain unresolved due to inconsistent or missing evidence
- Clamping to 0 applies when any tank level would go negative (e.g., H13 step 5, H17 step 5)
