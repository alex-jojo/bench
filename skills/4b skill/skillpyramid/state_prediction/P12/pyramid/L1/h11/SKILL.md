---
name: state-prediction-p12-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell-flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific neighbor effects after flipping the clicked cell using a reusable base operation.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: glyph and state | provides: flipped cell]
3. If glyph is g1 and value is 1:
   - Flip the cell below and the cell itself.
4. If glyph is g2 and value is 1:
   - Flip the cell above and the cell itself.
5. If glyph is g3 and value is 1:
   - Flip the cell itself.
6. Apply changes simultaneously to the original board state, ignoring boundaries and chaining.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
