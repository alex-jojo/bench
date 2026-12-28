---
name: cell-flip-operation
description: |
  Flips the clicked cell's value (0↔1) and applies neighbor effects based on the glyph and cell state
---

# Cell Flip Operation  

## Purpose  
Flips the value of a clicked cell (0↔1) and applies neighbor effects according to the glyph's rules.  

## When to Use  
- When a cell is clicked and its glyph determines the flip behavior.  
- When neighbor effects are defined by the glyph's specific rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the cell's value** (0→1 or 1→0).  
4. **Apply neighbor effects** based on the glyph's rules:  
   - For **g1**: No neighbors are affected.  
   - For **g2**: No neighbors are affected.  
   - For **g3**: Flip left and down neighbors if their original value is 0.  
5. **Update the board** using the original state before the click.  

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
