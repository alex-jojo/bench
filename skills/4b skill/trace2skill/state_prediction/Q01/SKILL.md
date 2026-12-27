---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
- K1 (R): BOTH_LEFT if both R cards in 1-3, BOTH_RIGHT if both in 4-6, else SPLIT
- K2 (B): BOTH_LEFT if both B cards in 1-3, BOTH_RIGHT if both in 4-6, else SPLIT
- K3 (G): BOTH_LEFT if both G cards in 1-3, BOTH_RIGHT if both in 4-6, else SPLIT

### Branch-Action Mapping
- K1 (R): 
  - BOTH_LEFT: swap left R card
  - BOTH_RIGHT: move right R card
  - SPLIT: swap R cards
- K2 (B): 
  - BOTH_LEFT: swap left B card
  - BOTH_RIGHT: move right B card
  - SPLIT: swap B cards
- K3 (G): 
  - BOTH_LEFT: swap left G card
  - BOTH_RIGHT: move right G card
  - SPLIT: move rightmost G card to end (special case)

### Verification Steps
1. Confirm branch type (BOTH_LEFT/BOTH_RIGHT/SPLIT)
2. Match inspected color's card positions to branch
3. Apply exact action (swap/move) as per branch rule
4. Verify cards are swapped/moved correctly

### Key-specific Examples
- K1 (R) SPLIT: Move R8 (pos4) → front, R4 (pos1) → pos2
- K2 (B) SPLIT: Swap B7 (pos3) ↔ B2 (pos6)
- K3 (G) BOTH_RIGHT: Move G3 (pos4) → end

### Pre-Action Check
Before applying actions: verify inspected color's cards are not already in target order to avoid redundant moves.
