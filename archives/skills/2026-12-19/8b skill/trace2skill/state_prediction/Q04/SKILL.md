# Complete skill directory

## File SKILL.md

---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Assign K1=R, K2=G, K3=B based on inspection_colors. Verify this mapping before any action.

### Color Handling Order
Process colors in inspection order: K1 (R) → K2 (G) → K3 (B) to prevent conflicts and ensure systematic progress.

### Pre-action and State Verification
1. Confirm target color distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT) before pressing.
2. Validate that the action will alter the queue; avoid presses that leave the queue unchanged.

### Key-specific Transition Rules
- **K1 (R)**:
  - BOTH_LEFT: Swap with positions 4-6
  - SPLIT: Move right R to position 3 (displacing card to 6)
  - BOTH_RIGHT: Swap with leftmost non-R cards
- **K2 (G)**:
  - BOTH_LEFT: Swap left pair (2-3) with right pair (4-5)
  - SPLIT: Swap right G with position 3
  - BOTH_RIGHT: Swap with leftmost non-G cards
- **K3 (B)**:
  - BOTH_LEFT: Move to positions 1-2
  - SPLIT: Swap right B with position 6
  - BOTH_RIGHT: Swap with leftmost non-B cards

### Split Case Handling
For detailed protocols, see [Split Case Handling](references/split-case-rules.md). Apply rules to move right-half cards toward target positions iteratively.

### Iterative Refinement
- Press keys up to two times for final adjustments if cards are half-aligned but misordered
- Validate position changes against before/after state comparisons
- Prioritize swaps that move cards closer to target locations

For detailed split case protocols, see [Split Case Handling](references/split-case-rules.md).


## File references/split-case-rules.md

## Split Case Handling
When a color is split:
1. Identify the right-half card (positions 4-6)
2. Swap it with position 6 (for K3) or 4 (for K1)
3. Repeat the same key until both cards are in target halves

**Example**: For K3 (B) in a split state:
- Swap right B with position 6
- Repeat until both B cards are in 4-6 positions

