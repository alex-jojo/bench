---
name: state-prediction-p08-h16
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with shared flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state-transition rules for glyphs g1, g2, and g3, delegating the core flip operation to a reusable atomic skill.

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state independently.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Flip the cell using [reuse skill: cell-flip-atomic | when: cell with glyph g1/g2/g3 is clicked | provides: flip operation]**.  
3. **Update neighbors**:  
   - For each neighbor, use the **neighbor_table** specific to the glyph:  
     - If the **clicked cell was 0** and the **neighbor was 0/1**, the neighbor remains **0/1**.  
     - If the **clicked cell was 1** and the **neighbor was 0/1**, apply the corresponding entry from the neighbor_table.  
4. **Apply changes simultaneously** using the original board state.  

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
