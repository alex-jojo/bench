# Complete skill directory

## File SKILL.md

---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Verification & Prioritization
1. Confirm pressed key's color matches inspection_colors (K1=B, K2=G, K3=R). Check both cards of the target color are present.
2. Prioritize colors in inspection order: B → G → R. Resolve furthest-from-target halves first.

### Case-Specific Rearrangement
- **BOTH_LEFT**: Swap within positions 1-3; prioritize leftmost card's earliest placement.
- **BOTH_RIGHT**: Shift to positions 4-6, ensuring leftmost card occupies earliest available position in right half.
- **SPLIT**: Swap across midpoint (3/4); verify both cards cross boundary post-action. Move right card to end or left card to front for direct alignment.

### Key-Specific Handling
- **K1 (Blue)**: BOTH_LEFT → positions 1-2; SPLIT → prioritize left half.
- **K2 (Green)**: BOTH_LEFT → positions 1-2; SPLIT → move left green card to end of queue.
- **K3 (Red)**: BOTH_LEFT → positions 1-2; SPLIT → move right red card to end of queue.

### Position Tracking & Validation
1. Log card positions after each action to avoid assumptions.
2. Validate color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) and confirm rearrangement rules match inspection_colors.
3. Always verify target configuration before executing actions.

### Iterative Workflow
- Apply keys in sequence: K1 → K3 → K1 → K3 → K2 → K1 → K2 for systematic resolution.
- Reuse keys for incremental progress, refining placements toward target state.

For detailed examples, see [transition-rule-evidence.md](references/transition-rule-evidence.md).


## File references/transition-rule-evidence.md

## Transition Rule Examples
- **Both-left failure**: G cards at 1 and 3 → fix by moving second card (G72) to position 1.
- **Both-right fix**: B cards at 5-6 → shift to 4-5 for further rearrangements.
- **Split case**: R card at 3 and 5 → move left card (position 3) first.
- **SPLIT verification**: Confirm cards cross midpoint after swap (e.g., position 3 ↔ 4).

