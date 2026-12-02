---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
- K1: Green (G)
- K2: Red (R)
- K3: Blue (B)

### Key Press Sequence
Always press keys in order: K1 → K2 → K3. This sequence ensures systematic card movement and avoids random rearrangements.

### Case Handling
When both cards are in the first three positions (BOTH_LEFT) or last three (BOTH_RIGHT), apply the corresponding rearrangement rule. For SPLIT (one in each half), prioritize moving the left card right or vice versa based on proximity to the target.

### Color-Specific Rearrangement
When pressing a key:
1. Identify the inspected color (e.g., K1=G)
2. Find both cards of this color in the current queue
3. Apply the rule (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on their initial positions:
   - BOTH_LEFT: both cards in positions 1-3
   - BOTH_RIGHT: both cards in positions 4-6
   - SPLIT: one card in each half
4. Only move the inspected color's cards; do not affect other cards

### Split Handling
If cards are split (one in each half), swap them directly. Prioritize middle positions for split cards to balance the queue.

### Validation Check
After each action, verify:
- The selected key matches the target color.
- Cards are moved between halves only when both are in the same half.
- Split cards are swapped with adjacent cards, not directly across the middle.
