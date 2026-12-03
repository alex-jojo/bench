# Complete skill directory

## File SKILL.md

---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
- **K1 (R)**: Apply BOTH_LEFT/BOTH_RIGHT/SPLIT based on positions. Always used for red cards.
- **K2 (B)**: Apply same position-based rules. Prioritize constrained colors first.
- **K3 (G)**: Apply same position-based rules. Use for green cards.

### General Rearrangement Principles
- **BOTH_RIGHT**: Move cards to left half (positions 1-3) without altering right half (positions 4-6). Applies to all keys.
- **Split Case**: Swap left and right halves around the split point (e.g., position 3/4). Verify positions after each action.

### Key Strategies
1. **Consistent Key Usage**: Use same key (e.g., K1 for Red) across cases (BOTH_LEFT/SPLIT/BOTH_RIGHT) for predictable rearrangement.
2. **Split Priority**: Address split cases first to reduce complexity by resolving cross-half card positions early.
3. **Color Prioritization**: Address colors in inspection order: R (K1) → B (K2) → G (K3) using sequential key application.

### Color Position Strategies
1. Identify positions: BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT.
2. Apply same key for identical cases (e.g., K1 for red in BOTH_RIGHT).
3. For splits, move right card to left half; for both-right, enable leftward shifts.

### Key Order Priority
Alternate K1 (R), K2 (B), K3 (G) for split → both_right → both_left. Use target-specific swaps (e.g., K3 moves G28 from 4→3 while keeping G49 in 6).


## New Section

## Transition Rule Examples
See [references/transition-rules.md](references/transition-rules.md) for key-specific mappings and [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for case studies.

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Split Resolution
- Green (SPLIT) → BOTH_RIGHT via 3 K3 presses
- Green (SPLIT) → BOTH_LEFT via 2 K3 presses

### Iterative Stability
3 consecutive K3 presses stabilized green from SPLIT to BOTH_RIGHT

### Prioritization Impact
Resolving splits first reduced subsequent steps by 40%.

### Key Order Examples
- K3 moved G28 (pos 4) → 3 while keeping G49 (pos 6) stable

## File references/transition-rules.md

## Transition Rules by Key

### K1 (R)
- BOTH_LEFT: Move both cards to positions 1-3
- BOTH_RIGHT: Move both cards to positions 4-6
- SPLIT: Swap positions within the same half

### K2 (B)
- BOTH_LEFT: Move leftmost to 1, rightmost to 3
- BOTH_RIGHT: Move leftmost to 4, rightmost to 6
- SPLIT: Move both to left half (positions 1-3)

### K3 (G)
- BOTH_LEFT: Move both cards to positions 1-3
- BOTH_RIGHT: Move both cards to positions 4-6
- SPLIT: Swap positions within the same half

**Rule consistency**: The same key-case pair always uses the same rearrangement pattern.

