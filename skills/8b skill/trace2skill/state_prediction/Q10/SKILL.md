---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Always use the key corresponding to the target color (K1 for G, K2 for B, K3 for R). This ensures the correct rearrangement rule (both-left, both-right, split) is applied based on card positions.

### Split Case Strategy
For split cases, apply the same key iteratively to refine positions within the correct half. Repeated actions with the same key gradually align cards to their target half. Check split status first: use BOTH_LEFT/BOTH_RIGHT only when both cards are in the same half (positions 1-3 or 4-6). For SPLIT states, prioritize keys with split colors (K1/G, K2/B, K3/R) to enable systematic rearrangement.

### Both-Half Handling
For BOTH_LEFT/BOTH_RIGHT cases: 
1. **Both Right (positions 4-6)**: Apply the key to swap cards into target order (e.g., K1 swaps G74 to 5 and G32 to 6).
2. **Both Left (positions 1-3)**: Systematically shift the left card to the opposite half (e.g., front) to create predictable rearrangement.

### Sequential Color Focus
Handle colors in target position sequence: blue (B) → red (R) → green (G). This ensures incremental adjustments without conflicts.

### Directional Movement
- BOTH_RIGHT → LEFT: Press the key to shift the color to the left half.
- BOTH_LEFT → RIGHT: Press the key to shift the color to the right half.
- **Final Adjustments**: Reapply the key to resolve minor misplacements (e.g., K1 swaps G74 and G32 in Step 6).

### Verification Steps
1. Confirm key-color alignment (e.g., K3 = red) before actions.
2. Track post-action positions to validate alignment.
3. Re-evaluate cases if cards cross halves during actions.

**Note**: Always prioritize inspection_colors: K1→G, K2→B, K3→R.
