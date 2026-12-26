---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Key Mapping
- K1: Green (G), K2: Red (R), K3: Blue (B)
- Use the assigned key for each color's rearrangement.

### Branch Determination
1. For the key's color, find both cards in the queue.
2. If both in positions 1-3: BOTH_LEFT
3. If both in 4-6: BOTH_RIGHT
4. If split: SPLIT

### Rearrangement Rules
- **BOTH_LEFT**: Swap the two cards of the target color in positions 1-3.
- **BOTH_RIGHT**: Swap the two cards of the target color in positions 4-6.
- **SPLIT**: Swap the cards across halves to align with the goal state (e.g., left card to 4-6, right card to 1-3).

### SPLIT Rule
When cards are split, swap the leftmost and rightmost instances of the target color. Example: B38 (pos3) → B24 (pos6).

### Validation Check
After applying an action:
- Confirm the swapped cards match the color and branch requirements.
- If queue unchanged, ensure the action was correctly identified (e.g., K1's G cards).

### Action Cost Reminder
Always apply the rule (even if queue remains unchanged). A press that leaves the queue unchanged still costs one action.

### Proven Key Sequence
Press K2 → K1 → K3 → K1 for systematic rearrangement.
