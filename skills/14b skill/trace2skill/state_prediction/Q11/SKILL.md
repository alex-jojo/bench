---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Apply the following precise rules for each key based on card distribution:

- **K1 (Red)**
  - **BOTH_LEFT**: Swap positions 1-3 (e.g., [R1, R2, X] → [R2, X, R1])
  - **BOTH_RIGHT**: Swap positions 4-6 (e.g., [X, Y, Z] → [Z, X, Y])
  - **SPLIT**: Move front R card to position 3 (e.g., [R1, X, Y] → [X, Y, R1])

- **K2 (Green)**
  - **BOTH_LEFT**: Swap positions 1-3 with 4-6 (e.g., [G1, G2, X] [Y, Z, W] → [Y, Z, W] [G1, G2, X])
  - **BOTH_RIGHT**: Swap positions 1-3 with 4-6 (same as BOTH_LEFT)
  - **SPLIT**: Swap positions 2-3 with 5-6 (e.g., [X, G1, G2] [Y, Z, W] → [X, Z, W] [Y, G1, G2])

- **K3 (Blue)**
  - **BOTH_LEFT**: Swap positions 1-2 and move back card to position 6 (e.g., [B1, B2, X] → [B2, X, B1])
  - **BOTH_RIGHT**: Swap positions 4-5 and move front card to position 3 (e.g., [X, Y, Z] [B1, B2, W] → [X, B1, Y] [Z, B2, W])
  - **SPLIT**: Move right B card to position 3 (e.g., [X, B1, B2] [G1, Y, Z] → [X, B2, G1] [B1, Y, Z])

### Branch Identification and Rule Application

1. **Determine Branch**: Locate the two cards of the inspected color and check their positions:
   - **BOTH_LEFT**: Both cards in positions 1-3
   - **BOTH_RIGHT**: Both cards in positions 4-6
   - **SPLIT**: One card in 1-3, one in 4-6

2. **Apply Key-Specific Rules**: Use the exact position mappings defined in the Key-Specific Rearrangement Rules section.

3. **Consistency Check**: After applying a rule, verify that the two inspected cards are now in the correct half (e.g., K3's SPLIT cards should move to positions 5 and 2).

## Target Position Tracking and Validation

- **Monitor Goal Cards**: After each action, explicitly check if target cards (e.g., R44, G76) have moved closer to their goal positions.
- **Validate Swaps**: If a swap leaves a target card misplaced (e.g., R44 in position 3 instead of 6), retrace the action to identify rule misapplication.
- **Use Before/After Comparisons**: Cross-reference the pre-action state with the recorded after-state to confirm rule compliance.
- **Success Record Citations**: For ambiguous cases, refer to validated examples (e.g., H12: K1/SPLIT → position 3, H14: K2/BOTH_LEFT → swap 1-3 with 4-6).
