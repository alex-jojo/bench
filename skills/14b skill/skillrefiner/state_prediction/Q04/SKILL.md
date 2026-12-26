---
name: q04-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Key-specific rearrangement rules
#### K1 (R)
- **BOTH_RIGHT**: Swap positions 1 and 6 (e.g., H05, H15 step 3). Complex rearrangements (e.g., H15 step 4) remain unresolved.
- **SPLIT**:
  - If right R is in position 4: Swap positions 3 and 6 (H04 step 1).
  - If right R is in position 6: Swap positions 4 and 5 (H04 step 3).
  - Right R in position 5 is unresolved (no evidence).
- **BOTH_LEFT**: Unresolved (conflicting observations: H10 step 4 vs. H16 step 2).

#### K2 (G)
- **BOTH_LEFT**: Swap positions 2 and 4 (e.g., H07 step 4, H18 step 1).
- **SPLIT**:
  - If right G is in position 6: Move to position 5, swapping with position 3 (H04 step 2).
  - If right G is in position 5: Move to position 4, swapping with position 3 (H04 step 5).
  - Conflicting evidence for G in positions 2/5 (H11) and 3/4 (H06) remains unresolved.
- **BOTH_RIGHT**: Unresolved (no confirmed evidence).

#### K3 (B)
- **BOTH_LEFT**: Rotate positions 1-3 (pos3→1, pos1→2, pos2→3) (e.g., H09 step 2, H20 step 1).
- **BOTH_RIGHT**: Swap positions 4 and 5, pushing B cards to end (e.g., H13 steps 5-6).
- **SPLIT**: Swap positions 4 and 6 (e.g., H04 step 4, H19 step 1). Complex cases (H19 step 6) remain unresolved.

### Unresolved cases
- K1/BOTH_LEFT (conflict between H10 and H16).
- K2/BOTH_RIGHT (no confirmed evidence).
- K3/SPLIT (H19 step 6 suggests additional complexity).
- K2/SPLIT (position-dependent variations in H11).

### Exceptions and fallback
- When multiple conditions overlap (e.g., K2/SPLIT with G in positions 2/5), prioritize position-specific rules.
- Unresolved branches default to no-op unless evidence suggests a pattern.
