---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Key Mapping
Use K1 for blue (B), K2 for green (G), and K3 for red (R). Always select the key matching the color of the cards being rearranged.

### Branch Determination
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in each half

### Action Rules
- **BOTH_LEFT**: Swap both cards within the left half (positions 1-3)
- **BOTH_RIGHT**: Swap both cards within the right half (positions 4-6)
- **SPLIT**: Swap the two cards across halves (e.g., left card to right half, right card to left half)

### Key Pressing Order
Apply keys in sequence: K1 → K3 → K2 to systematically progress toward the goal state.

### Split Handling
For split cases: Move split cards to opposite halves (e.g., left card to right half, right card to left half) to align with target positions.

### Final Step Validation
Verify the last action matches recorded before/after states. Use the same key and case for all presses in this attempt.

### Verification
1. Confirm correct branch applied for the key's color
2. Ensure only target color cards are rearranged
3. Validate no unintended card swaps
4. Check that the final state matches recorded before/after states
