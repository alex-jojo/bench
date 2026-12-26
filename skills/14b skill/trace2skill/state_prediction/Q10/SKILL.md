---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Apply these precise rules for each key and branch, validated by failure/success patterns:

#### K1 (G)
- **BOTH_LEFT**: Both G cards must stay in positions 1-3. Swap their positions if needed but do not cross the midpoint (e.g., [G, X, G, ...] → [G, G, X, ...]).
- **BOTH_RIGHT**: Both G cards must stay in positions 4-6. Swap their positions if needed but do not cross the midpoint (e.g., [..., G, X, G] → [..., G, G, X]).
- **SPLIT**: Move the left-side G card to position 3 and the right-side G card to position 4, swapping across the midpoint (e.g., [G, X, Y, Z, G, A] → [X, G, Y, G, Z, A]).

#### K2 (B)
- **BOTH_LEFT**: Swap position 4 (front of right half) with the rightmost B in positions 1-3 (e.g., [B, B, X, Y, Z, A] → [B, Y, X, B, Z, A]).
- **BOTH_RIGHT**: Swap position 1 (front) with the leftmost B in positions 4-6 (e.g., [X, Y, Z, B, B, A] → [B, Y, Z, X, B, A]).
- **SPLIT**: Swap the left B (positions 1-3) with the right B (positions 4-6). Note: Earlier instances show G cards also swapping positions (2 ↔ 6, 5 ↔ 4), indicating unresolved interactions between B and G cards in this case. Verify all card positions before/after to account for potential multi-color effects.

#### K3 (R)
- **BOTH_LEFT**: Move both R cards to front positions 1 and 2, pushing others right (confirmed working pattern). Example: [R, X, R, Y, Z, A] → [R, R, X, Y, Z, A].
- **BOTH_RIGHT**: Move the leftmost R in positions 4-6 to position 1 (e.g., [X, Y, Z, R, A, R] → [R, X, Y, Z, A, R]).
- **SPLIT**: Swap the left R (positions 1-3) with the right R (positions 4-6) (e.g., [R, X, Y, Z, R, A] → [Z, X, Y, R, R, A]).

### Validation Checkpoint
After applying a rule, verify:
1. Both cards of the inspected color are in their expected positions
2. Other cards remain in their original positions unless explicitly moved by the rule
3. No cross-half movements unless explicitly allowed by the rule (e.g., SPLIT cases)
4. The queue maintains exactly six distinct cards
5. For SPLIT cases with unresolved interactions (e.g., K2 SPLIT), cross-check with recorded before/after states to detect anomalies
