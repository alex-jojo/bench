---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### General Swap Rules
- **Both-Left/Both-Right**: When both target color cards are in positions 1–3 (left half), swap them to positions 4–6. If both are in positions 4–6 (right half), swap to 1–3. Always verify queue state post-swap.
- **Split Case**: When cards are split between halves, swap them to the left half. Confirm split configuration before execution.

### Verification and Prioritization
1. **Priority Order**: Address colors in sequence: B (K3) > G (K2) > R (K1) to minimize wasted actions and ensure progress toward the target.
2. **Verification Steps**: Every action must move inspected color cards closer to target positions, avoid redundant swaps, and maintain progress toward the goal sequence.
3. **No-Op Prohibition**: Do not perform actions that leave the queue unchanged. All actions must visibly progress toward the target configuration.

### Positional Split Handling
1. **Resolve SPLIT cases first**: When a color is split (one card in each half), press its inspection key to swap cards into target positions directly. This simplifies subsequent BOTH_LEFT/BOTH_RIGHT operations.
2. **Same-Half Priority**: When both cards of a color are in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT), swap them within that half to minimize actions.

### Conflict Resolution
- **Iterative Refinement**: Stop pressing a key once both cards of the color are in the correct half. This prevents unnecessary actions while maintaining progress.
- **Key Repetition**: For split colors, move one card to the right half without disrupting grouped colors. Repeat key presses to iteratively adjust positions (e.g., pressing K3 twice to fix B card placements).

### Case-Based Predictability
- **SPLIT**: Consolidate to a single half (e.g., K1/R in positions 1/6 resolved final steps)
- **BOTH_LEFT/BOTH_RIGHT**: Stabilize order via iterative key use (e.g., K2/G used twice to adjust split G cards)

**Warning**: Ignore split cases at your own risk—they often resolve critical final steps. Sequentially align colors (B → G → R) to create a clear path to target alignment.
