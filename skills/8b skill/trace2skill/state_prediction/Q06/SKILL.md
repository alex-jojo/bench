---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Assign actions strictly based on inspection_colors: K1→G, K2→B, K3→R. Never use a key for a color other than its assigned inspection color.

### Position Verification
Before any action, confirm target color's configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) by checking card positions. Failing this caused errors in H05 for K2.

### Case-Specific Rules
- **BOTH_LEFT**: Move second card to end of queue (e.g., G1 G2 → G1 [G2 moved to end]).
- **BOTH_RIGHT**: Shift cards to positions 4-6 as observed in successful transitions (e.g., R67 in position 3 and R22 in position 6).
- **SPLIT**: Swap left and right cards (e.g., G96 in position 2 with G93 in position 5). Prioritize split cases by:
  - **K1 (G)**: Move right card to left half first (e.g., G71 in position 6 → position 4).
  - **K2 (B)**: Keep left card in position 1 during split rearrangements (e.g., B62 in position 1 remains fixed).
  - **K3 (R)**: Swap left/right cards in split cases (e.g., R1 ... R2 → R2 ... R1).

### Goal Alignment Priority
Always prioritize actions that directly advance toward the recorded target configuration. Avoid arbitrary rule applications that do not contribute to the goal.

### Iterative Key Use
Repeated presses adjust positions incrementally. For example, K1 (G) can shift a card from left half to end of queue over multiple presses. Alternate between K1/K2/K3 to systematically adjust different colors independently.

### Invariant Detection
If a press leaves the queue unchanged, stop using that key to avoid wasting actions. Validate cases with no-effect actions to confirm state without altering it.
