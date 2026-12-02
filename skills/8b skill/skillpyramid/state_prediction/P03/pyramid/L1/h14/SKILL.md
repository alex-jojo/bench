---
name: state-prediction-p03-h14
description: |
  Skill: Applies glyph-specific toggle rules using atomic cell-value toggle
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle rules by reusing a basic cell-value toggle operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- When the task requires applying glyph-specific toggle patterns

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. **[reuse skill: toggle-cell-value | when: cell toggle needed | provides: 0 ↔ 1 flip]** 
   - Toggle the clicked cell's value using the atomic skill
3. **Apply glyph-specific neighbor toggles**:
   - **Glyph g1**: Toggle the cell directly below it (if not on the bottom row)
   - **Glyph g2**: Toggle adjacent cells to the left and right (if not on edges)
   - **Glyph g3**: Toggle adjacent cells above and below (if not on top/bottom rows)
4. **Apply all changes simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Validate neighbor cells toggled according to glyph rules
- Ensure no other cells have been modified

## Constraints / Guardrails
- **No chaining**: Only the clicked cell and its neighbors are affected
- **Boundary handling**: Edge cells only toggle available directions
- **State preservation**: All changes are based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- Neighbor cells are toggled according to glyph-specific rules
- All other cells remain unchanged
