---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
For each key:
1. Find both cards of the inspected color in the current queue
2. If both are in positions 1-3 → BOTH_LEFT
3. If both are in positions 4-6 → BOTH_RIGHT
4. If one is in each half → SPLIT

### Key-Color-Branch Rules

- **K1 (R)**:
  - BOTH_LEFT: Swap R cards in positions 1-3
  - SPLIT: Swap R cards across positions 3-4
  - BOTH_RIGHT: Swap R cards in positions 5-6

- **K2 (G)**:
  - BOTH_LEFT: Swap G cards in positions 1-3
  - SPLIT: Swap G cards across positions 3-4
  - BOTH_RIGHT: Swap G cards in positions 5-6

- **K3 (B)**:
  - BOTH_LEFT: No change to the queue when both B cards are in positions 1-3
  - SPLIT: Swap B cards across positions 3-4
  - BOTH_RIGHT: Swap B cards in positions 5-6

### Verification Step
Always verify that the two cards of the inspected color are in the correct branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) before applying the swap. If cards are in SPLIT, swap them across the middle (positions 3-4). If in BOTH_LEFT/BOTH_RIGHT, swap them within the same half.

### Action Cost
- Always cost 1 action, even if queue remains unchanged. Track budget strictly.

### Reference: transition-rule-evidence.md
> Use this reference for detailed rules about key-color-branch interactions. Specifically consult this file for: K1/R Split swap, K2/G Split no-change, and K3/B Split swap patterns.
