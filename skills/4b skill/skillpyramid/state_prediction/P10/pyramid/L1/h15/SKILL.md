---
name: state-prediction-p10-h15
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3 based on click rules and neighbor effects.

## When to Use  
- When a cell is clicked and its glyph determines the flip behavior.  
- When neighbor effects are defined by the glyph's specific rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
[reuse skill: cell-flip-operation | when: cell clicked with defined glyph | provides: cell flip and neighbor effects]  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the rule** based on the glyph:  
   - For **g1**: Flip the cell (no neighbor changes).  
   - For **g2**: Flip the cell and its right neighbor (regardless of cell value).  
   - For **g3**: Flip the cell (no neighbor changes).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

## Verification  
- Confirm the cell's value has flipped (0↔1).  
- Verify neighbor changes match the glyph's defined rules.  

## Constraints / Guardrails  
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Clip at board boundaries; ignore out-of-bounds neighbors.  
- Use the original board state for all calculations.  

## Output  
- The clicked cell's value flipped (0↔1).  
- Neighbor values updated according to the glyph's rules.
