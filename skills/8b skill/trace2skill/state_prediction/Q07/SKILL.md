---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-specific rearrangement rules

- **K1 (B)**: 
  - BOTH_LEFT: Move both B cards to the right half (e.g., positions 1&3 → 5&6)
  - BOTH_RIGHT: Swap B cards within the right half (e.g., positions 5&6 → 6&5)
  - SPLIT: Swap positions between halves (e.g., positions 3&5 → 1&4)

- **K2 (R)**: 
  - BOTH_LEFT: Swap positions 1 ↔ 5 (e.g., [R94, R13] → [R13, R94])
  - BOTH_RIGHT: Move both R cards to positions 3&4, shifting others right
  - SPLIT: Move right R card to position 3, left R card stays; shift others right

- **K3 (G)**: 
  - BOTH_LEFT: Move left G card to position 6, right G card stays
  - BOTH_RIGHT: Move both G cards to positions 3&6, shifting others right
  - SPLIT: Move right G card to position 3, left G card stays

### Verification Checklist
1. Confirm card positions match the case (BOTH_LEFT/BOTH_RIGHT/SPLIT)
2. Verify specific card priorities (e.g., G66 > G62, B55 prioritization)
3. Ensure movement follows exact position requirements
4. Validate no non-target cards are shifted during rearrangement
5. Always verify intermediate states against the target after each action
