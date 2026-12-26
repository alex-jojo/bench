# Complete skill directory

## File SKILL.md

---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Transition Rules

- **K1 (R):**
  - **BOTH_LEFT**: Right R moves to position 6, left R remains (e.g., [R42, B21, R99] → [G69, G87, R42, B21, R99, B70])
  - **BOTH_RIGHT**: First R moves to position 4, pushing preceding card right (e.g., [B68, G54, G22, R14, R93, B93] → [G54, G22, R14, R93, B93, B68])
  - **SPLIT**: Left R moves to position 5, right R remains

- **K2 (B):**
  - **BOTH_LEFT**: Second B moves to end of left half (e.g., [B68, B93, R14, G54, R93, G22] → [B68, R14, G54, R93, G22, B93])
  - **BOTH_RIGHT**: Rotate first three positions (e.g., [R99, G69, G87] → [G87, R99, G69])
  - **SPLIT**: Right B moves to position 1, left B stays (e.g., [R73, R6, B15, G97, G59, B53] → [B53, R6, B15, G97, R73, G97])

- **K3 (G):**
  - **BOTH_LEFT**: Move to positions 2-3, pushing preceding card to position 1 (e.g., [G54, G22, R14, R93, B68, B93] → [B68, G54, G22, R14, R93, B93])
  - **BOTH_RIGHT**: Move to positions 5-6 (e.g., [R6, G97, B15, R73, G59, B53] → [R6, G97, B15, R73, G59, B53])
  - **SPLIT**: Swap left and right G (e.g., [R6, G97, B15, R73, G59, B53] → [R6, G97, B15, R73, G59, B53])

### Case Handling
1. **Split Rule**: Always move left card to right half first (e.g., B in 1/5 → swap 1↔5, then adjust 5↔2)
2. **Both-Left/Right**: Maintain relative order within target half (e.g., R in 5/6 → 4/5; G in 1/2 → 5/6)

### Validation Requirements
1. Confirm action affects only target color cards
2. Verify card positions align with case-specific rules
3. Check intermediate states match goal constraints
4. Final check: Verify if current state matches goal configuration

For detailed rules on BOTH_RIGHT cases, see [Transition Rules](references/transition-rules.md). See [G Rearrangement Rules](references/g-rearrangement-rules.md) for G-specific patterns.


## File references/g-rearrangement-rules.md

## G Card Rearrangement Rules

### BOTH_LEFT
1. Identify leftmost G card (lower position number)
2. Move this card to position 1
3. Move the right G card to its correct final position

### SPLIT
1. Swap left G card with adjacent non-G cards to move it to position 1
2. Swap right G card with adjacent non-G cards to move it to position 6

Always verify card IDs match target order (G14 first, G16 last)

## File references/transition-rules.md

## Transition Rules for K1 and K3

### K1 - BOTH_RIGHT
Swap R cards with adjacent positions 4-6 (e.g., positions 4 and 5 swap with 5 and 6).

### K3 - BOTH_RIGHT
Move G cards to end of queue: positions 5 and 6 become 6 and 5.

*These rules ensure correct rearrangement while preserving budget efficiency.*

