# Complete skill directory

## File SKILL.md

---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-specific Rearrangement Rules
- **K1 (R)**: BOTH_LEFT → move both R cards to positions 5-6; BOTH_RIGHT → move to positions 1-2; SPLIT → swap left R with position 2 (e.g., R at 1 ↔ 2), right R remains.
- **K2 (G)**: BOTH_LEFT → move to positions 5-6; BOTH_RIGHT → move to positions 1-2; SPLIT → swap left G with position 6 (e.g., G at 3 ↔ 6), right G remains.
- **K3 (B)**: BOTH_LEFT → move to positions 4-6; BOTH_RIGHT → move to positions 1-3; SPLIT → move left B to position 3, right B to position 6 (e.g., B4 at 2 → 3, B18 at 4 → 6). If right B is at 5, move to 4 (transitioning to BOTH_RIGHT).

### Position Verification
Before applying any rule, confirm the target color's card positions:
- BOTH_LEFT: Both cards in 1-3 → maintain relative order in left half
- BOTH_RIGHT: Both cards in 4-6 → maintain relative order in right half
- SPLIT: One card in 1-3, one in 4-6 → move left card to position 2, right card to position 5

### Validation Checklist
1. Confirm the action targets the inspected color's cards
2. Check if positions changed as expected
3. Ensure no unintended swaps occur
4. Verify key-case combination follows fixed patterns
5. Monitor budget prioritization for direct alignment with target positions

### Reference Links
- [K1 BOTH_LEFT](references/k1_both_left.md)
- [K2 BOTH_RIGHT](references/k2_both_right.md)
- [K3 SPLIT](references/k3_split.md)


## File references/k1_both_left.md

## K1 BOTH_LEFT Rule
When both R cards are in positions 1-3, K1 action rearranges non-R cards in positions 4-6 by shifting leftward/rightward. Example: [B47, G73, G99] → [B47, G73, G99] (B47 leftward, G99 rightward).

## File references/k2_both_right.md

## K2 BOTH_RIGHT Rule
When both G cards are in positions 4-6, K2 action rearranges non-G cards in positions 1-3 by shifting leftward/rightward. Example: [R37, R95, B47] → [R37, R95, B47] (B47 leftward, B63 rightward).

## File references/k3_split.md

## K3 SPLIT Rule
When target color cards are split (one in 1-3, one in 4-6), K3 action consolidates both into the left half. Example: B47 (pos3) and B63 (pos6) → B47 moves to pos2, B63 to pos3.

