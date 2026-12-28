---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (G)
- **BOTH_LEFT**: Move both G cards to the right half (positions 4-6). Example: H12 step 1 (G cards at 2-3 → 6).
- **BOTH_RIGHT**: Move leftmost G to front. Example: H01 step 3 (G93 at 4 → 1), H17 step 2 (G cards at 4-5 → 1-6).
- **SPLIT**: No change. Example: H12 step 1 (G cards at 2-6 → 2-6), H08 step 5 (G cards at 1-5 → 4-5).

### K2 (R)
- **BOTH_LEFT**: Move both R cards to the right half. Example: H06 step 4 (R cards at 1-2 → 2-3), H12 step 3 (R cards at 1-3 → 2-4).
- **BOTH_RIGHT**: Swap R cards. Example: H14 step 2 (R cards at 1-2 → 2-3), H10 step 2 (R cards at 5-6 → 3-4).
- **SPLIT**: Swap R cards. Example: H08 step 4 (R cards at 2-4 → 3-6), H18 step 4 (R cards at 3-5 → 2-4).

### K3 (B)
- **BOTH_LEFT**: No change. Example: H01 step 6 (B cards at 1-3 → 1-3), H12 step 4 (B cards at 1-3 → 1-3).
- **BOTH_RIGHT**: Swap B cards. Example: H14 step 1 (B cards at 4-6 → 4-6), H10 step 5 (B cards at 4-5 → 4-5).
- **SPLIT**: Move left B to position 2, right B to 6. Example: H01 step 4 (B cards at 1-5 → 1-4), H05 step 5 (B cards at 1-5 → 2-6). **Conflict**: H18 step 1 (B cards at 2-6 → 1-3).

## Key observations
- H18 step 1 (K3 B split): B cards at 2-6 → 1-3 (conflicts with 'move to 2-6' rule).
- H14 step 1 (K3 B both right): B cards at 4-6 → 4-6 (conflicts with 'swap' rule).
- H10 step 2 (K2 R both right): R cards at 5-6 → 3-4 (conflicts with 'swap' rule).
