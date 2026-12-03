---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Case Verification & Key-Color Enforcement
Before pressing, confirm the color state (BOTH_LEFT/BOTH_RIGHT/SPLIT) for the key's assigned color (K1=B, K2=R, K3=G). Apply rearrangement rules only after validation. For SPLIT, ensure one card remains in left half (1-3) and one in right half (4-6). Track positions after each action.

### Color-Specific Rearrangement
- **BOTH_LEFT**: Move both cards to right half (positions 4-6) via swaps. Example: K1 (Blue) swaps leftmost with card after rightmost (positions 1-4, 3-5).
- **BOTH_RIGHT**: Move both cards to left half (positions 1-3). Example: K3 (Green) swaps rightmost with position 4.
- **SPLIT**: Move right card to target half (K2/R → left, K3/G → right). Prioritize splits early to minimize adjustments.

### Sequential Key Order
Use keys in fixed sequence: K1 (Blue) → K3 (Green) → K2 (Red) for systematic progress. Resolve splits first, then both-left/both-right configurations.

### Iterative Pressing
Repeatedly press same key for incremental alignment (e.g., K3 for G). Swap non-target cards indirectly to correct positions. Always verify intermediate states against target configuration.

### Validation Checks
1. Confirm swapped cards' new positions match expected outcomes.
2. Cross-check state after each press to avoid redundant actions.
3. Ensure inspection_colors (K1=B, K2=R, K3=G) are respected. Disregard inferred rules conflicting with fixed mappings.
