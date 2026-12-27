# Complete skill directory

## File SKILL.md

---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. For any key, first identify the two cards of the inspected color.
2. Determine the branch:
   - BOTH_LEFT if both cards are in positions 1-3
   - BOTH_RIGHT if both cards are in positions 4-6
   - SPLIT if one card is in each half
3. When in SPLIT, **swap the two cards** regardless of their positions.
4. Verify the action directly affects the inspected color's cards only.

### Color Association
When pressing a key, identify both cards of the color assigned to that key (e.g., K1=R requires R cards). Use BOTH_LEFT, BOTH_RIGHT, or SPLIT based on their positions.

### Key-specific branch rules

- **K1 (R):**
  - SPLIT: Swap cards to positions 3/5 (left/right)
  - BOTH_LEFT: Keep both in positions 1-3

- **K2 (G):**
  - SPLIT: Swap cards to positions 3/5 (left/right)
  - BOTH_LEFT: Keep both in positions 1-3

- **K3 (B):**
  - SPLIT: Swap cards to positions 4/6 (right/left)
  - BOTH_LEFT: Keep both in positions 1-3

Use these patterns to validate rearrangements during SPLIT and BOTH_LEFT cases.

### Position Verification Step
Before applying any key action, confirm the positions of the target color cards in the current state.

### Consistency Check
If a key and branch were used in a previous step, apply the same rearrangement rule in subsequent steps.

### Card Swapping Rules
- BOTH_LEFT/BOTH_RIGHT: Swap the two target color cards.
- SPLIT: Move left card to right half and vice versa.
- Always swap the two cards of the assigned color, not others.

### Action Cost
Each key press consumes one budget action even if the state remains unchanged.

### Reference
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of branch actions.

### Key-specific rules
- **K1 (R) Both Right**: Swap the two R cards when both are in positions 4-6.
- **K1 (R) Both Left**: Swap the two R cards in positions 1-3.
- **K2 (G) Both Left**: Swap G cards when both are in positions 1-3.
- **K2 (G) Split**: Swap G cards between positions 1-3 and 4-6.
- **K3 (B) Both Right**: Swap the two B cards when both are in positions 4-6.
- **K3 (B) Split**: Move B cards to positions 3-4 when split (one in each half).

### Verification steps
1. Confirm the color matches the key (K1=R, K2=G, K3=B).
2. Identify the split/both positions using the queue's current state.
3. Apply the corresponding rearrangement rule from the key-specific rules above.
4. Ensure the queue remains 6 cards long with no duplicates.


## File references/transition-rule-evidence.md

## Transition Rule Examples

### BOTH_LEFT Example
- Before: R1 (pos1), R2 (pos3)
- After: R2 (pos1), R1 (pos3)

### SPLIT Example
- Before: B1 (pos2), B2 (pos4)
- After: B2 (pos2), B1 (pos4)

### BOTH_RIGHT Example
- Before: G1 (pos5), G2 (pos6)
- After: G2 (pos5), G1 (pos6)

### Consistency Check
- If K1 (R) used BOTH_LEFT in step 1, use same rule in step 2.

