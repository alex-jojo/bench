# Complete skill directory

## File SKILL.md

---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Specific Verification
Always confirm the key's color (e.g., K2 = R) before acting. Only rearrange cards of this color. Cross-check `inspection_colors` to ensure alignment.

### Key-specific Rearrangement Rules
- **K1 (G)**:
  - **BOTH_LEFT**: Swap positions 1 and 2 (e.g., G7 ↔ 1, G24 ↔ 2)
  - **BOTH_RIGHT**: Split cards into left and right halves (e.g., positions 4/6 ↔ 3/5)
  - **SPLIT**: Swap positions 2 and 3 (e.g., G7 ↔ 2 ↔ 3, G24 remains in left half)
- **K2 (R)**:
  - **BOTH_LEFT**: Swap positions 1 and 2 (e.g., R7 ↔ 1, R24 ↔ 2)
  - **BOTH_RIGHT**: Swap positions 2 and 6 (e.g., R7 ↔ 6, R24 remains in right half)
  - **SPLIT**: Swap positions 2 and 4 (e.g., R7 ↔ 2 ↔ 4, R24 remains in right half)
- **K3 (B)**:
  - **BOTH_LEFT**: Swap positions 1 and 3 (e.g., B7 ↔ 1, B24 ↔ 3)
  - **BOTH_RIGHT**: Swap positions 4 and 6 (e.g., B7 ↔ 4, B24 ↔ 6)
  - **SPLIT**: Swap positions 3 and 4 (e.g., B7 ↔ 3 ↔ 4, B24 remains in right half)

### Split Prioritization
When a color is split (one card in each half): prioritize K1 (G) > K2 (R) > K3 (B) for action resolution. Verify final positions against `inspection_colors` priority.

### Validation Step
Always check if target card positions (e.g., G59 at 2, B24 at 1) align before proceeding. For detailed examples, refer to [transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

## Split Rearrangement Rules

### K1 (G)
- Left card moves to position 3.
- Right card remains in position 6.

### K2 (R)
- Left card moves to position 1.
- Right card remains in position 6.

### K3 (B)
- Left card moves to position 2.
- Right card moves to position 5.
- First card is moved to the end.

