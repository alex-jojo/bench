---
name: base-cell-flip
description: |
  Base atomic capability: Flipping a clicked cell's value between 0 and 1 without affecting neighbors. Delegates to self for core toggling logic.
---

# Base Cell Flip  

## Purpose  
Toggle a clicked cell's value between 0 and 1 independently of its original state.  

## When to Use  
When a cell is clicked and no neighbor-based rules are applicable.  

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. [reuse skill: base-cell-flip | when: cell clicked | provides: value toggle]  
2. Identify the clicked cell's glyph.  
3. Check its original value (0 or 1).  
4. Flip the cell's value: 0 → 1 or 1 → 0.  
5. Leave all neighboring cells unchanged.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
