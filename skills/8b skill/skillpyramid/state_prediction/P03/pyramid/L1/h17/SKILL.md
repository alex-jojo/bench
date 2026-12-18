---
name: state-prediction-p03-h17
description: |
  Applies glyph-specific transition rules using a reusable toggle-cell operation
---

# Skill for P03: Board Transition Rules

## Purpose
Applies glyph-specific transition rules to a 3x3 board using a reusable cell toggle operation.

## When to Use
When resolving board state transitions for P03 tasks with glyph-based interaction rules.

## Inputs / Expected Context
- 3x3 board state with cells labeled A-I
- Glyph type of the clicked cell (g1, g2, g3)
- Original cell values before any transitions

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the toggle-cell operation** to the clicked cell:
   - [reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation]
4. **Apply glyph-specific neighbor rules** using the original board state:
   - **g1**: Flip right and down neighbors **if they were 1**.
   - **g2**: Flip left neighbor **if it was 0**.
   - **g3**: No neighbor changes.
5. **Simultaneously update all affected cells** using the original board state.
6. **Clip at boundaries** (e.g., ignore out-of-bounds neighbors).

## Verification
Confirm the clicked cell's value has been inverted using the original board state. Validate neighbor changes match glyph-specific conditions.

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors.
- Neighbor interactions are glyph-specific and context-dependent.
- Applies simultaneously with other cell updates using the original board state.

## Output
Updated board state with the clicked cell toggled and glyph-specific neighbor changes applied.
