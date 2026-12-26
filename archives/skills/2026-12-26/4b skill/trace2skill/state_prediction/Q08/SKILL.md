---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Pair Rules

- **K1 (G):**
  - BOTH_LEFT: Keep both G cards in positions 1-3.
  - BOTH_RIGHT: Keep both G cards in positions 4-6.
  - SPLIT: Swap G cards between halves (position 1-3 and 4-6).

- **K2 (R):**
  - BOTH_LEFT: Keep both R cards in positions 1-3.
  - BOTH_RIGHT: Keep both R cards in positions 4-6.
  - SPLIT: Swap R cards between halves (position 1-3 and 4-6).

- **K3 (B):**
  - BOTH_LEFT: Keep both B cards in positions 1-3.
  - BOTH_RIGHT: Keep both B cards in positions 4-6.
  - SPLIT: Swap B cards between halves (position 1-3 and 4-6).

### Branch Determination
1. For the chosen key, identify both cards of the assigned color.
2. If both are in positions 1-3: use BOTH_LEFT.
3. If both are in positions 4-6: use BOTH_RIGHT.
4. If split: use SPLIT.
5. Verify positions before applying any action.

### Action Scope
- Only rearrange cards of the assigned color.
- Do not move cards of other colors during action.
- After applying, confirm the assigned color's cards are in expected positions.

### SPLIT Handling
Swap the two cards between halves (e.g., position 1 → 4). For BOTH_LEFT/BOTH_RIGHT: swap the two cards within the same half (e.g., positions 1 → 2 for BOTH_LEFT). Always verify that the swap matches the branch type.

### Sequential Key Presses
Press keys in order (K1 → K2 → K3) to align target cards incrementally. Check branch type before each press based on current card positions.

### Validation
Verify action effects match recorded before/after states in analysis records. Ensure no cards are moved outside their designated half (left or right).
