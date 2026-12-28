---
name: state-prediction-p11-h02
description: |
  State transition rules for glyphs g1, g2, g3 with cell value flipping.
---

# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Purpose  
Apply consistent cell value flipping rules for glyphs g1, g2, g3 based on click interactions.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked and no neighbor-based rules are applicable.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Check its original value (0 or 1).  
3. [reuse skill: base-cell-flip | when: cell clicked | provides: value flip]  
4. No neighbors are modified by the click.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
