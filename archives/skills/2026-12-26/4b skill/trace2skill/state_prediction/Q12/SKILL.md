---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Key Associations
Use K1 for B, K2 for G, and K3 for R. Each key swaps the two cards of its assigned color.

### Branch Determination
Identify branch (BOTH_LEFT/BOTH_RIGHT/SPLIT) based on card positions:
- BOTH_LEFT: both cards in positions 1-3
- BOTH_RIGHT: both cards in positions 4-6
- SPLIT: one card in each half

### Key-Specific Rules
- **K1 (B)**: ALWAYS swap both cards in the same half (BOTH_LEFT/BOTH_RIGHT)
- **K2 (G)**: WHEN BOTH_LEFT, swap cards within first half (positions 1-3)
- **K3 (R)**: WHEN SPLIT, swap cards between halves (position 3 ↔ 4)

### Consistency Check
- Same key and case must use identical rearrangement across all presses
- Always verify card positions before applying rules
- Verify action outcome matches branch type; splits from incorrect assumptions are invalid transitions

### Iterative Pressing Strategy
Repeat key presses sequentially to gradually align cards. For example, pressing K3 (R) twice moves R cards toward their target positions.

### Split Card Handling
When two cards of the target color are split (one in front, one in back), press the key again to swap their positions.

### Key Order for Systematic Rearrangement
Use K1 (B) → K2 (G) → K3 (R) in sequence to systematically move color pairs to target positions.
