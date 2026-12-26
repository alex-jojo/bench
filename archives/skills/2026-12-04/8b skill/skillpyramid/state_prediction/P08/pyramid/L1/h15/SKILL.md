---
name: state-prediction-p08-h15
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 using toggle-cell-value
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules by reusing the base toggle operation for all glyphs.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As a specialized skill for glyph-based toggle logic

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, g3)

## Workflow
1. **Identify Glyph and Cell Value**:  
   - Determine the glyph (g1, g2, g3) and the current value (0 or 1) of the clicked cell.  
   - **Clipping**: Ensure adjacent cells are within the 3x3 grid boundaries.

2. **Apply Base Toggle Operation**:  
   ```text
   [reuse skill: toggle-cell-value | when: cell is clicked | provides: value inversion]
   ```  
   - Toggle the clicked cell's value using the base operation.

3. **Conditional Neighbor Toggling**:  
   - If the original cell value was **1**:  
     - Toggle adjacent cells (up, down, left, right) using the original board state.

4. **Simultaneous Updates**:  
   - Apply all changes **simultaneously** using the **original board** state before the click.  

5. **Boundary Handling**:  
   - For cells on the edge, only valid adjacent cells (within the grid) are toggled.  

## Verification
- Confirm the clicked cell's value has flipped
- Ensure adjacent cells are toggled only when the original value was 1
- Validate boundary behavior for edge cells

## Constraints / Guardrails
- Does not affect neighboring cells unless the original value was 1
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks
- Preserves the original board state for simultaneous updates

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- Adjacent cells are toggled if the original value was 1
