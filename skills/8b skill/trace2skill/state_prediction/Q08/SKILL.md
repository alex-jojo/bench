---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Rearrangement Rules
1. **Split Case** (cards in positions 1-3 and 4-6): Move left card to position 2, right card to position 5.
2. **Both_Left** (cards in 1-3): Move both cards to positions 2 and 3 (preserve order).
3. **Both_Right** (cards in 4-6): Move both cards to positions 5 and 6 (preserve order).

### Key-Specific Movement Rules
- **K1 (G)**: When both G cards are in the right half (positions 4-6), move them to the left half (positions 1-3). When both are in the left half, move to the right half. Split cases follow the opposite-half movement pattern.
- **K2 (R)**: When both R cards are in the right half, move to the left half. When both are in the left half, move to the right half. Split cases follow the opposite-half movement pattern.
- **K3 (B)**: When both B cards are in the left half (positions 1-3), move them to the right half (positions 4-6). When both are in the right half, move to the left half. Split cases follow the opposite-half movement pattern.

### Validation Checklist
1. Identify color and position state (both_left/both_right/split).
2. Apply key-specific rules from above.
3. Verify card IDs match inspection_colors map.
4. Confirm movement follows explicit position mappings (e.g., split: left→2, right→5; both_left→2-3, both_right→5-6).
5. Avoid redundant actions: If a key press leaves the queue unchanged, reassess rule application (e.g., pressing K3 on BOTH_RIGHT B cards in positions 4-5 yields no change).

### Key Action Verification
1. **Confirm color card positions**: Before pressing a key, verify the positions of the target color's cards (e.g., G for K1) using the inspection_colors map.
2. **Enforce rule consistency**: Ensure the same key and case (e.g., K2 in SPLIT) always apply identical rearrangement logic across all steps.

### Color Position Verification
Before applying any key action, explicitly confirm the positions of both cards of the inspected color (per inspection_colors). For example, for K3 (B), verify both B cards' positions (e.g., 4 and 6) to determine BOTH_RIGHT case.

### Targeted Manipulation
Always directly manipulate the two inspected-color cards during rearrangement. Avoid rotating/non-target card changes (e.g., first three cards) when the inspected color's cards are in the right half (positions 4-6). Non-target cards must remain untouched in all cases.
