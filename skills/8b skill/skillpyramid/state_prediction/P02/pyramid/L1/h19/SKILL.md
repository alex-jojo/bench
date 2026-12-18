---
name: state-prediction-p02-h19
description: |
  Skill for P02: Apply glyph-specific transition rules using the toggle-cell operation
---

# Skill for P02: Apply Glyph-Specific Transition Rules

## Purpose
Apply glyph-specific transition rules using the toggle-cell operation for cell state changes.

## When to Use
When handling cell clicks with glyph-specific neighbor interaction rules in a 3x3 board.

## Inputs / Expected Context
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's original value (0 or 1)
- Board state with 9 cells labeled A-I

## Workflow
1. Identify the glyph of the clicked cell
2. Check the original value of the clicked cell (0 or 1)
3. Apply the glyph-specific rule:
   - **g1**: [reuse skill: toggle-cell | when: g1 cell is clicked | provides: toggle clicked cell]  
     Toggle the cell directly below (if value 1) or above (if value 0)
   - **g2**: [reuse skill: toggle-cell | when: g2 cell is clicked | provides: toggle clicked cell]  
     Toggle all adjacent cells (up, down, left, right)
   - **g3**: [reuse skill: toggle-cell | when: g3 cell is clicked | provides: toggle clicked cell]  
     No neighbor effects
4. Clip at boundaries (no cells outside the 3x3 grid)
5. Simultaneously update all affected cells using the original board state

## Verification
- Confirm the clicked cell's value is toggled
- Validate neighbor toggles match the glyph's rule
- Ensure boundary cells do not trigger invalid operations

## Constraints / Guardrails
- No chained clicks or delayed effects
- All updates apply simultaneously using original state
- Glyph-specific rules override base toggle operation

## Output
Board state with cell values updated according to glyph-specific transition rules
