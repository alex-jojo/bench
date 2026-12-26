---
name: state-prediction-p03-h17
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggling
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle rules to cells based on their value (0 or 1), using a reusable cell toggle operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- When the task requires applying glyph-specific toggle rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule**:
   - **g1**:  
     - [reuse skill: toggle-cell-value | when: clicked cell is 1] and toggle adjacent cells (up, down, left, right).  
     - [reuse skill: toggle-cell-value | when: clicked cell is 0] and toggle adjacent cells (up, down, left, right).  
   - **g2**:  
     - [reuse skill: toggle-cell-value | when: clicked cell is 1] and toggle the cell to the left.  
     - [reuse skill: toggle-cell-value | when: clicked cell is 0] and toggle the cell to the left.  
   - **g3**:  
     - [reuse skill: toggle-cell-value | when: clicked cell is 1] and toggle adjacent cells (up, down, left, right).  
     - [reuse skill: toggle-cell-value | when: clicked cell is 0] and toggle adjacent cells (up, down, left, right).  
4. **Apply changes simultaneously** using the original board state.

## Verification
- Confirm the clicked cell's value has flipped as per the glyph's rule.  
- Ensure adjacent cells are toggled only when specified by the glyph's rule.  
- Validate that all changes are applied based on the board state before the click.

## Constraints / Guardrails
- **Neighbor toggling**: Only apply to adjacent cells as defined by the glyph's rule.  
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered.  
- **State preservation**: All changes are applied based on the board state before the click.  

## Output
- The clicked cell's value is toggled (0 ↔ 1) as per the glyph's rule.  
- Adjacent cells are toggled only when specified by the glyph's rule.
