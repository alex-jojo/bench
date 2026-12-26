---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Case Determination
- Check card positions: 
  - BOTH_LEFT: both cards in positions 1-3
  - BOTH_RIGHT: both cards in positions 4-6
  - SPLIT: one card in each half

### Color-Key Mapping
- K1: Red (R) swaps both R cards
- K2: Blue (B) swaps both B cards
- K3: Green (G) swaps both G cards

### Rearrangement Rules
- **BOTH_LEFT**: Swap the two cards within the first half (positions 1-3)
- **BOTH_RIGHT**: Swap the two cards within the second half (positions 4-6)
- **SPLIT**: Do not swap; cards remain in their respective halves

### Verification Steps
- After rearrangement, confirm both cards of the inspected color are in the correct half (BOTH_LEFT: 1-3; SPLIT: swapped between halves)
- Ensure no card moves beyond its designated half (e.g., B cards never in 4-6 during BOTH_LEFT)
- Verify the final state matches the recorded target exactly

### Color-Order Strategy
- Process colors in order: R → G → B to build toward the goal configuration
- Follow K1 (R) → K2 (B) → K3 (G) for consistent key actions

### Consistency Check
- Ensure the same rearrangement rule is applied for the same key/case
- Do NOT change the rule unless explicitly instructed by new state observations
