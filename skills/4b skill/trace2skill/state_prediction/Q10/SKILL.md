# Complete skill directory

## File SKILL.md

---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Case Identification
- Use BOTH_LEFT if both color cards are in positions 1-3, BOTH_RIGHT if both are in 4-6, and SPLIT if one is in each half.
- Apply the same rearrangement rule for a key across all cases.

### Key-Color Mapping
- K1: Green (G)
- K2: Blue (B)
- K3: Red (R)

### Rearrangement Rules
- BOTH_LEFT: Swap within left half
- BOTH_RIGHT: Swap within right half
- SPLIT: Swap cards between halves

### Swapping Strategy
1. Identify target color via key-color mapping
2. Determine case based on card positions
3. Swap pairs according to case rule
4. Verify target state after each press

### Position Verification
Before pressing a key, confirm both cards' positions for the inspected color. This ensures correct rearrangement rules (BOTH_LEFT, BOTH_RIGHT, or SPLIT) are applied.

### Key Press Sequence
Press K2 → K1 → K3 → K3 → K2 in sequence to systematically align colors. Repeat a key when its color is in the same half (BOTH_LEFT/BOTH_RIGHT) to finalize placement.

### Target-Driven Swaps
Prioritize moving cards to their target positions in the goal state. Focus on cards that directly align with the final state

### Split Case Priority
Prioritize SPLIT cases for cross-half swaps to resolve positional conflicts


## References

### [transition-rule-evidence.md](references/transition-rule-evidence.md)
Detailed transition rules based on success patterns.

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Key Press Sequence
- Press K3 (R) first to align red cards.
- Follow with K1 (G) to position green cards.
- Finalize with K2 (B) for blue cards.

### Repeating Presses
- When a color is in the same half (BOTH_LEFT/BOTH_RIGHT), repeat the key press to finalize card placement.

### Color Rearrangement
- BOTH_LEFT: Move both cards to positions 1-3
- BOTH_RIGHT: Move both cards to positions 4-6
- SPLIT: Swap cards between halves

### Validation
Check that after each press, the color's cards are in the correct half per the inspection_colors map.

