---
name: state-prediction-p01-h10
description: |
  Skill Output with Reused Cell Toggle Operation
---

### Skill Output

# Transition Rules for Glyphs g1, g2, and g3

## Glyph g1 (g1) Transition Rule
- **Rule**: Clicking a g1 cell (glyph g1) toggles its own cell and the two adjacent cells (up/down/left/right) if the clicked cell is 0, and toggles the cell's state. 

## Glyph g2 (g2) Transition Rule
- **Rule**: Clicking a g2 cell (glyph g2) toggles its own cell and the two adjacent cells (up/down/left/right) if the clicked cell is 1, and toggles the cell's state. 

## Glyph g3 (g3) Transition Rule
- **Rule**: Clicking a g3 cell (glyph g3) toggles its own cell and the two adjacent cells (up/down/left/right) if the clicked cell is 0, and toggles the cell's state. 

## Application Procedure

1. **Identify the Glyph**: Determine the glyph (g1, g2, or g3) of the clicked cell.
2. **Check State**: Check whether the clicked cell is 0 or 1 before the click.
3. **Apply Rule**:
   - **For g1**: 
     - [reuse skill: cell-toggle-rule | when: clicked cell is g1 | provides: toggle cell value]
     - If the clicked cell is 0, toggle the two adjacent cells (up/down/left/right).
     - If the clicked cell is 1, toggle the two adjacent cells (up/down/left/right).
   - **For g2**: 
     - [reuse skill: cell-toggle-rule | when: clicked cell is g2 | provides: toggle cell value]
     - If the clicked cell is 1, toggle the two adjacent cells (up/down/left/right).
     - If the clicked cell is 0, toggle the two adjacent cells (up/down/left/right).
   - **For g3**: 
     - [reuse skill: cell-toggle-rule | when: clicked cell is g3 | provides: toggle cell value]
     - If the clicked cell is 0, toggle the two adjacent cells (up/down/left/right).
     - If the clicked cell is 1, toggle the two adjacent cells (up/down/left/right).
4. **Boundary Handling**: If the clicked cell is at the edge of the board, only toggle the cells that exist (e.g., no cell to the left of the leftmost cell).

## Unresolved Cases

- The exact behavior of the glyphs when the clicked cell is at the edge of the board is not fully clarified in the provided data.
- The interaction between different glyphs and their transition rules is not explicitly detailed, but the rules are assumed to be consistent across all instances of the same glyph.
