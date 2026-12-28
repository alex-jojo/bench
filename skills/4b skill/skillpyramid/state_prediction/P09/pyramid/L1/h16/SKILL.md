---
name: state-prediction-p09-h16
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell flip
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3, delegating core cell flipping to a base skill.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked and the goal is to apply its specific state transition rules.  
- As a specialized skill that builds on the foundational cell-flip operation.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The original state of neighboring cells.

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Check the cell's current value (0 or 1).  
3. [reuse skill: cell-flip-base | when: cell is clicked | provides: flip the cell's value]  
4. Apply glyph-specific neighbor flipping rules:  
   - For **g1**: Flip right and down neighbors based on the cell's value.  
   - For **g2**: Flip left and down neighbors based on the cell's value.  
   - For **g3**: Flip right and up neighbors based on the cell's value.  
   - Only flip neighbors if they are 1 (when the cell is 0) or 0 (when the cell is 1).  

## Verification  
- Confirm the clicked cell's value has been flipped (0→1 or 1→0).  
- Verify neighboring cells have been modified according to the glyph's rules.  

## Constraints / Guardrails  
- Neighbors are only flipped if they exist (e.g., edge cells have fewer neighbors).  
- The base cell-flip operation is applied first, then glyph-specific neighbor rules.  
- Assumes the clicked cell is within bounds and has valid neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with neighbors modified according to the glyph's rules.
