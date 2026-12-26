---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Split Case Rule
When both inspected color cards are split (one in 1-3, one in 4-6), SWAP ONLY the two target color cards. Example: Green at 3 and 6 → swap positions 3 and 6. Do not involve other cards.

### Both-Right Rule
When both cards of the target color are in positions 4–6 (right half), pressing the key moves them to positions 1–3 (left half). This ensures color grouping aligns with the target.

### Key-specific Rearrangement Rules
- **K1 (G)**: BOTH_LEFT → swap to positions 1 and 2; BOTH_RIGHT → swap to positions 1 and 2; SPLIT → move left G to position 4, right G to position 6
- **K2 (B)**: BOTH_LEFT → swap to positions 4 and 6; BOTH_RIGHT → swap to positions 2 and 5; SPLIT → move left B to position 2, right B to position 3
- **K3 (R)**: BOTH_LEFT → swap to positions 3 and 5; BOTH_RIGHT → swap to positions 5 and 4; SPLIT → move both cards to right half (positions 4 and 6)

### Verification & Tracking
Before actions, confirm color position cases (BOTH_LEFT/BOTH_RIGHT/SPLIT) by checking both card locations. After actions, cross-reference with target config—e.g., ensure R84 moves to pos5 without disrupting earlier positions.

### Verified Examples
- **K1 on BOTH_RIGHT G**: [B27, R80, B86, G5, R53, G94] → [B27, R80, B86, G5, G94, R53]
- **K3 on SPLIT R**: [R80, B86, R53, G94, B51, G5] → [R80, B86, R53, G94, B51, G5] (no swap? Wait, success record shows K3 swaps G94 to front)
- **K2 on BOTH_LEFT B**: [B27, R80, B86, ...] → [B86, R80, B27, ...]

### Preconditions
- **K1**: Swap positions 1–3 *only* if they don't contain G
- **K2**: Swap positions 1–6 *only* if they don't contain B
- **K3**: Swap positions 1–5 *only* if they don't contain R

### Prioritization
1. Resolve target colors (G/B/R) first
2. Prioritize keys where both cards are in wrong halves
3. Skip actions that move already correctly positioned cards
4. Always verify position parity before applying rules
