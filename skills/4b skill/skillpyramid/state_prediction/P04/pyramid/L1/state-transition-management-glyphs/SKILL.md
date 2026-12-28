---
name: state-transition-management-glyphs
description: |
  High-level abstraction for managing state transitions of glyphs g1, g2, and g3 based on cell value and neighbor interactions.
---

# State-Transition Management for Glyphs g1, g2, g3  

## Purpose  
Coordinates state transitions for glyphs g1, g2, and g3 by applying glyph-specific rules to clicked cells, including value flipping and neighbor modifications.  

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and the task requires predicting the board state after the click.  

## Inputs / Expected Context  
- A board state with cells labeled by glyphs (g1, g2, g3).  
- The clicked cell's position and original value (0 or 1).  
- The glyph type of the clicked cell.  

## Workflow  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the glyph's specific rule**:  
   - **g1**: Flip the cell (0 ↔ 1). No neighbors are affected.  
   - **g2**: Flip the cell (0 ↔ 1). Neighbors are modified based on the cell's original value (e.g., flip right neighbor if 1, left neighbor if 0).  
   - **g3**: Flip the cell (0 ↔ 1). Neighbors are modified based on the cell's original value (e.g., flip left and down neighbors if 1, left neighbor if 0).  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

## Verification  
- Confirm that the clicked cell's value flips as per its glyph's rule.  
- Validate that neighbor modifications align with the glyph's defined stencil (e.g., left, right, down).  

## Constraints / Guardrails  
- Each glyph's rules are applied independently.  
- Neighbor interactions are determined by the glyph's specific stencil (e.g., "self", "left", "right", "left_down").  
- Boundary conditions (e.g., edge cells) are respected by clipping out-of-bounds neighbors.  

## Output  
A predicted board state after applying the glyph-specific transition rules to the clicked cell.
