---
name: state-prediction-p02-h04
description: |
  Skill for P02: Transition Rules for Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for P02: Transition Rules for Glyphs g1, g2, g3

## Purpose
Define transition rules for glyphs g1, g2, and g3, using a shared toggle operation for cell value inversion.

## When to Use
When applying glyph-specific transition rules to a 3x3 board state, with the core toggle operation reused from a lower-level skill.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type (g1, g2, or g3)

## Workflow
1. [reuse skill: toggle-cell | when: clicked cell is toggled | provides: toggle cell value]  
   - For g1 and g2: Invert clicked cell value (0↔1) via toggle-cell. Neighbors remain unchanged.  
   - For g3: Invert clicked cell value (0↔1) via toggle-cell, then apply right neighbor rule.  

2. **Glyph g3 Special Rule**:  
   - If right neighbor exists and its value is 1, flip it to 0.  
   - Other neighbors (up, left, down) remain unaffected.  

3. Leave all other cells unchanged.  

## Verification
- Confirm the clicked cell's value has changed via toggle-cell.  
- For g3, verify right neighbor (if exists) is flipped to 0 when its value was 1.  
- Ensure no other neighbors are modified.  

## Constraints / Guardrails
- No boundary-specific behavior for toggle-cell.  
- g3's right neighbor rule only applies when value is 1.  
- Applies simultaneously to all cells in the board state

## Output
- Clicked cell value inverted (0↔1) via toggle-cell.  
- For g3, right neighbor (if 1) flipped to 0.  
- All other cells remain unchanged.
