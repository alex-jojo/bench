---
name: q01-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Key-specific rules

#### K1 (Red)
- **SPLIT**: Move the rightmost red card to the front. (H05, H16, H18)
- **BOTH_LEFT**: Swap the two red cards. (H06, H02)
- **BOTH_RIGHT**: Swap the two red cards. (H05, H06, H16, H18)

#### K2 (Blue)
- **SPLIT**: Swap the two blue cards. (H05, H06, H10, H11, H12, H14, H17, H18)
- **BOTH_LEFT**: Move the rightmost blue card to the end. (H05, H06, H12, H13, H15, H18)
- **BOTH_RIGHT**: Move the leftmost blue card to the front. (H05, H10, H12, H15, H18)

#### K3 (Green)
- **SPLIT**: Move the rightmost green card to the end. (H05, H06, H10, H11, H12, H13, H14, H15, H18)
- **BOTH_LEFT**: Move the rightmost green card to the end. (H15, H13, H19)
- **BOTH_RIGHT**: Unresolved (conflicting traces: H07 step 4 shows no change, H07 step 6 shows swap; H10 step 4 shows swap, H10 step 6 shows swap)

### General action logic
1. **Identify the inspected color** (K1: R, K2: B, K3: G) and determine the card positions (split, both left, both right).
2. **Apply the key-specific rule** for the determined case.
3. **Swap** exchanges the two cards of the inspected color in place.
4. **Move** relocates the specified card to the end of the queue, preserving other card order.

### Key observations
- **K3 BOTH_LEFT conflict**: H06 (swap) vs H15, H13, H19 (move right G to end) → unresolved.
- **K3 BOTH_RIGHT conflict**: H07 (no change/swapped) vs H10 (swapped) → unresolved.
- **K1 BOTH_RIGHT**: Consistent swap in H05, H06, H16, H18.
- **K2 BOTH_LEFT**: Consistent move right B to end in H05, H06, H12, H13, H15, H18.

