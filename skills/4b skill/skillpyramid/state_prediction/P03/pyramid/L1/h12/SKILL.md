---
name: state-prediction-p03-h12
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3
---

# Board Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply consistent cell value flipping rules for glyphs g1, g2, and g3, delegating core operations to a reusable skill.

## When to Use  
- When processing board transitions for glyphs g1, g2, or g3.  
- As a base skill for higher-level board-state prediction tasks.  

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  
- The original board state for neighbor calculations.  

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. [reuse skill: cell-value-flip | when: glyph clicked | provides: value flip]  
3. Use the original board state to calculate neighbor interactions.  
4. Apply neighbor rules as defined in the neighbor_table_00_01_10_11 stencil.  
5. Update the board state simultaneously for all cells.  

## Verification  
- Confirm the clicked cell's value has flipped (0 ↔ 1) via the reused skill.  
- Ensure no unintended changes to neighboring cells.  
- Validate neighbor updates match the neighbor_table_00_01_10_11 rules.  

## Constraints / Guardrails  
- Reuse of "cell-value-flip" ensures uniform flipping behavior across all glyphs.  
- Neighbor rules apply only to cells with defined stencil interactions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with neighbor updates applied as per the stencil rules.
