---
name: state-prediction-p11-h04
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state transitions for glyphs g1, g2, and g3 when clicked, including neighbor effects.

## When to Use  
When a cell is clicked and its glyph determines the transition rules.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the glyph of the clicked cell.  
2. Check its original value (0 or 1) before the click.  
3. Apply the rule for the glyph:  
   - For **g1**: Flip the cell, and if the right neighbor exists, apply the rule based on its state.  
   - For **g2**: [reuse skill: base-cell-flip | when: any glyph | provides: flip cell without neighbors]  
   - For **g3**: Flip the cell, and if the right neighbor exists, apply the rule based on its state.  
4. Update all cells simultaneously using the original board state.  
5. Clip at boundaries and ignore cells outside the grid.  

## Verification  
Confirm the clicked cell's value toggles (0 ↔ 1) and neighbors are affected only as per the glyph's rules.  

## Constraints / Guardrails  
- Neighbor rules only apply to g1 and g3.  
- Boundary cells (edges of the board) are treated as having no neighbors.  
- Base flip (no neighbor changes) is delegated to `base-cell-flip`.  

## Output  
The clicked cell's value is flipped (0 ↔ 1) according to the glyph's rules, with neighbors modified as specified.
