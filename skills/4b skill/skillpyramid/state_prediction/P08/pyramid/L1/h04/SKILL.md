---
name: state-prediction-p08-h04
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state-transition rules for glyphs g1, g2, and g3 based on cell clicks.

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires applying specific state transitions based on glyph type.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the rule**:  
   - **g1**: [reuse skill: cell-flip-atomic | when: g1 | provides: flip]  
   - **g2**: [reuse skill: cell-flip-atomic | when: g2 | provides: flip]  
   - **g3**: If the cell is 1 → flip to 0; if 0 → no change.  
4. **No neighboring cells are modified** (clipped at boundaries, no chained clicks).  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0) for g1/g2.  
- Ensure g3 flips 1→0 when the cell is 1 and leaves 0 unchanged.  
- Ensure no changes occur to adjacent cells.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

## Output  
- The clicked cell's value is flipped (0↔1) for g1/g2.  
- g3 flips 1→0 when the cell is 1; 0 remains unchanged.  
- All other cells remain unchanged.
