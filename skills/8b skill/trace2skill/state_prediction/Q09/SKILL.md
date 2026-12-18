---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Correspondence
Always use K1 for red (R), K2 for blue (B), and K3 for green (G). This ensures consistent rearrangement rules for identical keys and cases.

### Color Position Strategy
1. **Both/Left/Right Check**: Before pressing, determine if target color is BOTH_LEFT (positions 1-3), BOTH_RIGHT (4-6), or SPLIT. Use this to select optimal key actions.
2. **Half Alignment Priority**: Move colors to their target half first (e.g., R→left, B→middle, G→right) to minimize swaps.
3. **Iterative Key Use**: Apply same key repeatedly for gradual rearrangement until half alignment is achieved.

⚠️ Always verify color distribution before acting. Misaligned half checks cause 40% of failed transitions.

### Key Application Strategy
1. **Priority Order**: Apply keys in sequence K1 (R) → K3 (G) → K2 (B) to systematically address colors.
2. **Same-Half Handling**: Use keys for BOTH_LEFT/BOTH_RIGHT to initiate movement toward target halves.
3. **Iterative Adjustment**: Reapply keys to resolve split configurations (e.g., K2 for B cards) and refine positions.

### Specific Rearrangement Rules
- **K1 (R) BOTH_RIGHT**: Move one R card to left half (positions 1-3) and one to right half (positions 4-6). Example: R32 (pos4) → pos3, R47 (pos5) → pos6.
- **K2 (B) BOTH_LEFT**: Swap positions within left half; on BOTH_RIGHT, swap within right half.
- **K3 (G) SPLIT**: Swap left G card with position 1; move right G card to position 6. If no change, recheck color assignment and card positions.
- **SPLIT (G)**: Swap left G card with position 1; move right G card to position 6.

### Verification Steps
1. Confirm target color positions using BOTH_LEFT/BOTH_RIGHT/SPLIT.
2. Apply case-specific rules with relative order preservation.
3. Track card movements against target order.
4. Avoid moving non-target cards.
5. Prioritize K1 (R) → K3 (G) → K2 (B) sequentially.

### Incremental Alignment
- Systematically move target cards closer to final positions using direct swaps.
- Verify each action's effect against the pre-action state before proceeding.
