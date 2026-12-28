---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (B)
- **BOTH_LEFT**: Swap both B cards to the right half (positions 4-6). Example: H07, H18.
- **BOTH_RIGHT**: Swap both B cards to the left half (positions 1-3). Example: H07, H18.
- **SPLIT**: Move the left B card to the right half. Example: H02 step 5, H03 step 5 (conflict with swap in H03 step 5).

### K2 (G)
- **BOTH_LEFT**: Do nothing. Example: H07, H16.
- **BOTH_RIGHT**: Move the first G card to the left half. Example: H04 step 5, H18 step 4.
- **SPLIT**: Move the second G card to the left half. Example: H02 step 1 (conflict with H14 step 4 where cards remain unchanged).

### K3 (R)
- **BOTH_LEFT**: Move the first R card to the left half. Example: H03 step 1, H18 step 2.
- **BOTH_RIGHT**: Move the first R card to the left half (conflict with H20 where no change occurred).
- **SPLIT**: Move the right R card to the left half. Example: H04 step 5, H15 step 4 (conflict with H15 step 4 where no change occurred).

## Key_observations
- H02 step 5: K1 (B) split moves left B to right half (conflict with H03 step 5 swap).
- H14 step 4: K2 (G) split remains unchanged (conflict with H02 step 1 rule).
- H15 step 4: K3 (R) split leaves unchanged (conflict with H04 step 5 rule).
- H20: K3 (R) both in right half has no effect (conflict with H03 step 1 rule).

## Conflicts
- K1 (B) split behavior is inconsistent between H02 and H03.
- K2 (G) split behavior varies between H02 and H14.
- K3 (R) split and both-right behavior has conflicting outcomes in H15 and H20.

confidence:0.75