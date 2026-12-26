# Complete skill directory

## File SKILL.md

---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Position Classification
1. For target color, check both card positions:
   - BOTH_LEFT: positions 1-3 for both cards
   - BOTH_RIGHT: positions 4-6 for both cards
   - SPLIT: one card in 1-3, one in 4-6

### Key-Color Mapping
1. **Always check inspection_colors** to determine which key affects target cards. For example, G99/G23 (green) require K2. Verify color assignments by cross-referencing card IDs with inspection_colors before pressing any key.

### Color-Specific Rearrangement Rules

For each color:
- **Blue (K1)**: BOTH_LEFT → swap right card to position 6; BOTH_RIGHT → swap left card to position 1; SPLIT → move right card to position 4
- **Green (K2)**: BOTH_LEFT → move right card to end; BOTH_RIGHT → move left card to start; SPLIT → move right card to position 3
- **Red (K3)**: BOTH_LEFT → move right card to position 5; BOTH_RIGHT → move left card to position 2; SPLIT → move right card to position 4

### Key Strategies
- **Color Prioritization**: Follow inspection key order: K3 (Red) → K2 (Green) → K1 (Blue) → K3 (Red). This ensures progressive rearrangement without disrupting previously fixed elements.
- **Both-left cases**: Repeatedly apply the same key to move both cards to the front while preserving order (e.g., K1 for B when both in positions 1-3)
- **Split colors**: Press the key to move both cards to the left half (positions 1-3), simplifying alignment
- **Target order**: Prioritize keys based on target positions: R (4-5) → B (2-3) → G (1 and 6) for final adjustments

### Split Case Handling
1. Prioritize consolidating into a single half (BOTH_LEFT/BOTH_RIGHT) using iterative swaps.
2. Move the rightmost target card to the end of the queue incrementally.
3. Maintain relative order during transitions to avoid unintended displacements.

### Iterative Swapping
Apply key actions repeatedly to refine positions:
- For SPLIT: Swap non-target cards across halves to align positions.
- For BOTH_LEFT/BOTH_RIGHT: Move cards to the opposite half systematically.
- Track progress through incremental adjustments.

### Pre-Action Verification
1. Confirm color card positions: For split cases, verify both cards of the target color are in positions 1-3 and 4-6 respectively.
2. Avoid non-target swaps: Focus only on rearranging the two color cards in split scenarios.
3. Validate before action: If cards are not in split positions, skip until proper alignment is achieved.

### Relative Order Maintenance
Preserve the relative sequence of cards within the same half during rearrangement. For example, G cards were moved without altering their relative order to avoid progress disruption.

### Checklist
1. Verify card positions → Apply color-specific rules → Execute targeted repositioning
2. Confirm inspection color assignments before pressing any key
3. Prioritize keys based on target positions and color-specific rules
4. Maintain relative order within halves during transitions
5. Use iterative swaps to refine positions systematically

### Reference Links
- [K1 BOTH_RIGHT Rule](references/k1-both-right.md): Explicit swapping strategy for blue cards in right half
- [K2 SPLIT Rule](references/k2-split.md): Mandatory left-half repositioning for green cards in split cases


## File references/k1-both-right.md

## K1 BOTH_RIGHT Rule
When both blue cards are in positions 4-6:
1. Identify target positions from inspection_colors map
2. Swap cards to match goal configuration
3. Verify positions 2 and 6 align with required order

## File references/k2-split.md

## K2 SPLIT Rule
When green cards split between halves:
1. Move right-half green card to left half (positions 1-3)
2. Maintain left-half green card position
3. Confirm split alignment with target state requirements

