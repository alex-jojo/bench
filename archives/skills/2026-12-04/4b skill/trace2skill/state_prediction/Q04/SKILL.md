---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Key Mapping
- K1: Red (R)
- K2: Green (G)
- K3: Blue (B)

### Case Determination
Before pressing a key:
1. Identify the positions of the key's color cards
2. Apply BOTH_LEFT if both are in positions 1-3
3. Apply BOTH_RIGHT if both are in 4-6
4. Apply SPLIT if one is in each half

### Rearrangement Rules
- **BOTH_LEFT**: Swap cards within positions 1-3 without crossing into the second half
- **BOTH_RIGHT**: Keep both cards in positions 4-6; no card may move to positions 1-3
- **SPLIT**: Swap cards between halves (e.g., position 2 → 4) but do not move them beyond their half

### Key Sequence
Apply keys in the order K1 → K2 → K1 → K3 → K2 → K2 to systematically progress toward the goal state

### Verification Check
Before pressing: Confirm the key matches the color and the rearrangement rule applies to the card positions. Failing this leads to invalid transitions

### Color-Specific Swapping Strategy
During each key press, swap the two cards of the inspected color (R/G/B) based on the key (K1/K2/K3). This ensures consistent rearrangement of the queue.

### Case Handling
When both cards are in the same half (BOTH_LEFT/BOTH_RIGHT), swap them directly. When split (SPLIT), prioritize moving the left card to the left half or the right card to the right half first.

### Consistent Rearrangement Rules
When the same key and case (BOTH_LEFT/BOTH_RIGHT/SPLIT) are used, apply the same swap rule to maintain predictability.

### Target Priority
First move cards of the inspection color (target) using the chosen key. This minimizes conflicts and ensures predictable state transitions

See references/transition-rule-evidence.md for exact card-swapping patterns
