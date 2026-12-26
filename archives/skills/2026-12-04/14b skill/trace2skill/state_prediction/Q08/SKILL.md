---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state by first determining the positions of the target color's cards:
1. Identify if both cards are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split.
2. Apply the corresponding rearrangement rule for the key's color (e.g., K3 for blue).
3. Compare before/after states, noting that repeated key presses may cycle through configurations.
4. Account for indirect effects: actions on one color can shift other colors' positions.

### Case Classification Checklist
1. For the target color, identify both card positions in the current queue
2. Check if both are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split between halves (SPLIT)
3. Verify using zero-based indexing: positions 0-2 and 3-5 for Python-style arrays

### Key-Color Verification
Before executing any action:
- Cross-check the pressed key's inspection color (e.g., K1→G, K2→R, K3→B) against the cards' colors
- Confirm the action only affects cards of the inspected color
- Reject any move that manipulates unrelated colors

### Key-Specific Rearrangement Rules

- **K1 (G):**
  - **SPLIT**: Swap positions 1 ↔ 4 (e.g., G58@1 and G77@4 → G77@1, G58@4)
  - **BOTH_LEFT**: Swap positions 2 ↔ 3
  - **BOTH_RIGHT**: Swap positions 5 ↔ 6

- **K2 (R):**
  - **SPLIT**: Swap positions 3 ↔ 5
  - **BOTH_LEFT**: No effect (cards already terminal)
  - **BOTH_RIGHT**: Swap positions 4 ↔ 6

- **K3 (B):**
  - **SPLIT**: Swap positions 2 ↔ 6
  - **BOTH_LEFT**: No effect
  - **BOTH_RIGHT**: Swap positions 1 ↔ 2

### Validation Checkpoints
1. Before pressing a key, verify the inspected color's card positions using the inspection_colors map.
2. Apply the corresponding key's rearrangement rule for the observed case (SPLIT/BOTH_LEFT/BOTH_RIGHT).
3. Confirm the new state matches the recorded after-state in the analysis records.

## Strategic Workflows
- **Split Pair Resolution**: When a color pair is SPLIT, pressing their corresponding key in one action resolves the split (e.g., K2 moves R cards from positions 2 and 4 to 3 and 6). Avoid multi-step actions for splits.
- **Iterative Key Application**: Repeatedly pressing the same key can progressively reposition cards. For example, pressing K1 twice may shift G cards from position 4 to the front.
- **Cyclic Manipulation**: Repeatedly pressing the same key in the same state may rotate elements incrementally (e.g., pressing K3 twice with both blue cards in the right half rotates the first three positions left twice).
- **Indirect Movement**: Pressing a key for one color can cause other colors to shift. For example, pressing K2 (red) when both red cards are in the left half can move green cards from the right half to the front.

### Avoid Redundant Actions to Conserve Budget
Before pressing a key, verify that the action will alter the queue. For instance, pressing K1 when G cards are already in BOTH_RIGHT has no effect. Skip such actions to preserve budget for meaningful transitions.
