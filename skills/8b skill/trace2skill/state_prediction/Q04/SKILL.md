---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Inspection Precedence
Key actions only affect cards matching the inspected color. For example, K1 (red) must only manipulate red cards (R55/R57). Verify the inspected color's card positions before any rearrangement.

### Key-Specific Rearrangement Rules

- **K1 (R):**
  - BOTH_LEFT: Move both Rs to right half (positions 4-6), swap non-R cards in right half
  - BOTH_RIGHT: Move rightmost R to position 1, keep left R in place
  - SPLIT: Swap position 3 ↔ 6 (right R to front, left R to middle)

- **K2 (G):**
  - BOTH_LEFT: Move both Gs to right half (positions 4-6), swap non-G cards in right half
  - BOTH_RIGHT: Move rightmost G to position 1, keep left G in place
  - SPLIT: Swap position 2 ↔ 4 (right G with position 3 card), prioritize G5 (target card) first

- **K3 (B):**
  - BOTH_LEFT: Move both Bs to right half (positions 4-6), swap non-B cards in right half
  - BOTH_RIGHT: No effect (invariant); verify card positions before applying
  - SPLIT: Swap position 4 ↔ 6 (right B to position 6), keep left B in place

### Split Rule Enforcement
1. Move left-half card to right-half while maintaining relative order.
2. Keep right-half card in original position.

### Target Alignment
All moves must directly contribute to the target configuration. Avoid displacing cards unless their new position is explicitly required by the target.

### Verification Checklist
1. Confirm color distribution (BOTH_LEFT/BOTH_RIGHT/SPLIT) before applying rules.
2. Track card positions across steps to detect unintended shifts.
3. Validate state changes post-action against expected configuration.
