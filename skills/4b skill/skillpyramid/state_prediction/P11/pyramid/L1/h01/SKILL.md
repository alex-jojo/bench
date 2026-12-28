---
name: state-prediction-p11-h01
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3
---

# Board Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply universal cell-flip rules for glyphs g1, g2, and g3, delegating to a base atomic skill.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and no neighbor-based rules are applicable.

## Inputs / Expected Context  
- A cell with glyph g1, g2, or g3.  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph (g1, g2, or g3).  
2. [reuse skill: base-cell-flip | when: clicking glyph | provides: flip operation]  
3. Verify the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
