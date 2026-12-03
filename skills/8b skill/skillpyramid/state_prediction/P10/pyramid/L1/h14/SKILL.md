---
name: state-prediction-p10-h14
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules based on cell state, using a reusable toggle operation for core cell flipping.

## When to Use
- When handling transitions for glyphs g1, g2, or g3
- As a specialized extension of the base cell toggle operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, or g3)

## Workflow
1. **Identify glyph type** and cell state (0/1)
2. **Apply base toggle** using [reuse skill: toggle-cell-value | when: cell is clicked | provides: 0 ↔ 1 flip]
3. **Execute glyph-specific rules**:
   - **g1**: No additional changes
   - **g2**: If cell is 1, toggle cell to the right (if within bounds)
   - **g3**: No additional changes
4. **Apply all changes simultaneously** using the original board state

## Verification
- Confirm base toggle operation works (0 ↔ 1)
- Validate glyph-specific neighbor toggles (only for g2)
- Ensure boundary conditions prevent out-of-bounds access

## Constraints / Guardrails
- Only affects target cell and specified neighbors
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes
- Glyph-specific rules override base operation when applicable

## Output
- Base cell value toggled (0 ↔ 1)
- Optional neighbor toggles for g2 cells
