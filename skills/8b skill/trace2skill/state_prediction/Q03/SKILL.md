# Complete skill directory

## File SKILL.md

---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Verification
Before pressing any key, cross-check the inspection_colors mapping (K1:G, K2:R, K3:B) to ensure actions target the correct color. Misaligned color assignments cause unintended state changes.

### Case Determination
Track both cards of the target color post-verification. Use BOTH_LEFT (positions 1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half) to select the correct rearrangement rule.

### Rearrangement Rules
- **BOTH_LEFT**: Move right card to right half (positions 4-6); maintain left card's order in left half.
- **BOTH_RIGHT**: Move left card to left half (positions 1-3); maintain right card's order in right half.
- **SPLIT**: Move left card to front half (position 2 for K1, position 1 for K2, front half for K3). For K1 (G), prioritize splitting to left-right; for K2 (R), prioritize left-to-right splits; for K3 (B), move split cards to right-half.

### Key-specific Behavior
- **K1 (G)**: Always split cards between halves if possible. Prioritize moving left card to position 2.
- **K2 (R)**: Prioritize moving left card to position 1. Maintain original order in both halves.
- **K3 (B)**: Swap both cards in BOTH_RIGHT cases to maintain relative order. Move split cards to right-half.

### Validation
Always verify card positions match inspection_colors (K1:G, K2:R, K3:B) post-action. Confirm color distribution (BOTH_LEFT/BOTH_RIGHT/SPLIT) before pressing to ensure alignment with current state.

### Key Order Strategy
Press keys in order: K3 (B) → K2 (R) → K1 (G) to systematically address card positions.

### Half Alignment Rule
Only press a key when the target color's cards are in the same half (BOTH_LEFT/BOTH_RIGHT). This minimizes unnecessary movements.

### Side-Effect Warning
Actions on one color may indirectly rearrange non-target cards. Always verify all card positions after each press.

For detailed examples, see [references/transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

## Transition Rule Details

### Split Color Handling
When a color is split (positions 1-3 and 4-6), pressing its key swaps left and right cards. Example: K1 (G) in split state swaps G cards between halves.

### Sequential Alignment
Follow color order (e.g., G, B, R) to progressively align cards. Adjust earlier colors before moving to later ones.

### Right-Half Stability
When both cards are in positions 4-6, pressing the key swaps them with adjacent cards to finalize their positions. Use K3 (B) for B cards in step 7, as observed.

