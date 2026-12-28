---
name: state-prediction-p08-h15
description: |
  When to use state-prediction-p08-h15.
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3 by delegating to the atomic cell-flip operation.

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state independently.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. [reuse skill: cell-flip-atomic | when: cell has glyph g1/g2/g3 | provides: flip cell value (0↔1) without neighbor effects]  
4. **No neighboring cells are modified** (clipped at board edges and not modified).  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure no changes occur to adjacent cells.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

## Output  
- The clicked cell's value is flipped (0↔1).  
- All other cells remain unchanged.
