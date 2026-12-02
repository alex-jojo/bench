---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Case Determination
- For each key's color, check card positions: 
  - BOTH_LEFT: both cards in positions 1-3
  - BOTH_RIGHT: both cards in positions 4-6
  - SPLIT: one card in each half

### Key-Color Mapping
K1=R, K2=G, K3=B. Use this correspondence to identify target cards.

### Rearrangement Rules
Apply same rule for same key/case. For SPLIT, swap cards between halves; for BOTH_LEFT/BOTH_RIGHT, move pair as a unit.

### Key Order Strategy
Use K2→K3→K2→K1→K3→K2→K1 sequence for systematic progress. Repeat K2 for fine-tuning.

### Split Case Action
- When cards are split, swap them to align with target positions.

### Positional Handling
If both cards are in the same half, apply the key to move them to the target half. For split positions, use the key to gradually move cards toward the target half.

### Sequential Strategy
Plan actions to systematically move cards toward the target state, prioritizing colors with cards closest to their target positions.

### Case Verification
1. For the inspected color, check both card positions:
   - BOTH_LEFT: both in 1-3
   - BOTH_RIGHT: both in 4-6
   - SPLIT: one in each half
2. Apply rearrangement rule strictly: BACK_HALF cards must remain in 4-6 when using BOTH_RIGHT
3. Verify after-action positions match the applied case rule

### Color-Specific Action Validation
1. After each key press, confirm the after state only involves cards of the assigned color (e.g., K2 (G) must only move G cards)
2. Ensure both instances of the assigned color are moved during the action
3. Check the card positions: if both cards are in positions 1-3, use BOTH_LEFT; if both in 4-6, use BOTH_RIGHT; if split, use SPLIT
4. Reject transitions where the action affects cards of other colors

### Common Mistakes to Avoid
- Never split when both cards are in same half
- Ensure BACK_HALF cards stay in 4-6 when using BOTH_RIGHT
- Always verify after-action positions match the applied case rule
