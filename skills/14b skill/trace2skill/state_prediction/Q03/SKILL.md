---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Inspection Color Mapping
Before acting, verify the color inspected by each key:
- K1: Green (G)
- K2: Red (R)
- K3: Blue (B)

### Verification and Application Steps

1. **Verify key-color mapping**: Cross-reference the pressed key (K1/K2/K3) with inspection_colors (K1:G, K2:R, K3:B) to ensure the correct target color is isolated.
2. **Determine branch explicitly**: For the target color's two cards, check their positions:
   - **BOTH_LEFT**: both in positions 1-3
   - **BOTH_RIGHT**: both in positions 4-6
   - **SPLIT**: one in 1-3, one in 4-6
3. **Apply rule consistently**: Use the exact rearrangement pattern defined for [key][branch] combinations. Always verify the new state matches the rule's effect after each action.

### Key-Specific Rearrangement Rules

- **K1 (G)**
  - **BOTH_LEFT**: Swap positions 1-2 and 5-6 (e.g., cards in 1 and 2 swap, cards in 5 and 6 swap)
  - **BOTH_RIGHT**: Swap positions 4-5 and 6-3 (e.g., cards in 4 and 5 swap, card in 6 moves to 3)
  - **SPLIT**: Swap positions 1-6 and 2-5 (e.g., left card moves to 6, right card moves to 5)

- **K2 (R)**
  - **BOTH_LEFT**: Swap positions 1-6 (e.g., left card moves to 6, right card moves to 1)
  - **BOTH_RIGHT**: Swap positions 4-5 (e.g., cards in 4 and 5 swap)
  - **SPLIT**: Swap positions 2-4 and 3-6 (e.g., left card moves to 4, right card moves to 6)

- **K3 (B)**
  - **BOTH_LEFT**: Swap positions 3-4 and 5-6 (e.g., cards in 3 and 4 swap, cards in 5 and 6 swap)
  - **BOTH_RIGHT**: Swap positions 4-5 and 6-3 (e.g., cards in 4 and 5 swap, card in 6 moves to 3)
  - **SPLIT**: Swap positions 1-4 and 2-6 (e.g., left card moves to 4, right card moves to 6)

**Critical**: Applying the wrong branch rule (e.g., using SPLIT logic when cards are BOTH_LEFT) results in invalid state changes and wasted budget steps.

### Key-Branch Rule Consistency
- Each key/branch pair (e.g., K1-Both_Left) must have a fixed rearrangement rule. Validate this rule across multiple transitions before generalizing.
- Document observed position swaps for each key/branch case using before/after state comparisons.
- Avoid assuming rules for unobserved key/branch combinations; require explicit evidence from transitions.

### Validation Checkpoints
1. After identifying a key/branch case, compare at least two transitions to confirm rule consistency.
2. Record the exact source positions swapped for each key/branch rule in your analysis.
3. If a rule appears inconsistent, flag it for re-evaluation rather than applying assumptions.

### Examples of Key-Branch Rules

- **K1 (G) with BOTH_LEFT**: Example: [G8, R54, R88, B77, G77, B71] → [R54, G8, R88, B77, G77, B71] (swap 1-2 and 5-6)
- **K2 (R) with SPLIT**: Example: [G8, R13, B71, G77, R54, B77] → [G8, B77, B71, G77, R54, R13] (swap 2-6)
- **K3 (B) with SPLIT**: Example: [R88, B59, G8, R54, G77, B64] → [R88, B59, B64, R54, G77, G8] (swap 1-4 and 2-6)

Always verify the pre-action state to confirm the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) before applying the rule.
