---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Case Identification
Before each action, verify the target color's card positions:
- BOTH_LEFT: Both cards in positions 1–3
- BOTH_RIGHT: Both cards in positions 4–6
- SPLIT: One card in each half

**Color-Key Association**: K1 = blue, K2 = red, K3 = green. Ensure actions only affect cards of the target color.

### Key-Specific Rearrangement
- **K1 (B)**:
  - BOTH_LEFT: Swap positions 1 and 3
  - BOTH_RIGHT: Swap positions 4 and 6
  - SPLIT: Move left card to position 5, right card to position 6
- **K2 (R)**:
  - BOTH_LEFT: Swap positions 1 and 3
  - BOTH_RIGHT: Swap positions 4 and 6
  - SPLIT: Move left card to position 4, right card to position 5
- **K3 (G)**:
  - BOTH_LEFT: Move right card to position 6
  - BOTH_RIGHT: Swap positions 4 and 6
  - SPLIT: Move both cards to left half (goal requires G22 first position)

### Split Case Handling
1. Prioritize moving split-color cards to target halves (e.g., K2/R to right half, K3/G to left half)
2. Swap non-target cards in split regions to reposition target colors
3. Verify both cards' positions before pressing

### BOTH_RIGHT Enforcement
- Maintain cards strictly within 4–6; preserve relative order
- If out of target order, swap within the right half
- Flag splits between halves as invalid for BOTH_RIGHT cases

### Progress Verification
After each action:
1. Cross-check state against goal configuration
2. Confirm queue alters (discard no-op actions)
3. Apply iterative key use for incremental refinement

### Constraint Sequencing
1. Address misaligned cards first (e.g., K1 for blue in 4–6)
2. Use inspection_colors (K1: B, K2: R, K3: G) to prioritize keys with most misaligned colors
3. Document observed rules for each key's behavior in different cases
