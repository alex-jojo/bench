---
name: state-prediction-p10-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with delegated cell-flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3 by delegating cell-flip operations to a lower-level skill.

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
3. [reuse skill: cell-flip-operation | when: glyph and cell value | provides: flip and neighbor effects]  
4. **Apply boundary conditions**:  
   - If a neighbor is out of bounds, it is clipped (unchanged).  
   - If the rule specifies a self-stencil (no neighbors), no changes occur.  
5. **Example**:  
   - Clicking a g3 cell with value 0 (e.g., C) flips itself and its left neighbor (B).  

## Verification  
- Confirm the cell's value has flipped (0↔1).  
- Verify neighbor changes match the glyph's defined rules.  

## Constraints / Guardrails  
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Clip at board boundaries; ignore out-of-bounds neighbors.  
- Use the original board state for all calculations.  
- Delegate cell-flip logic to the `cell-flip-operation` skill for consistency.  

## Output  
- The clicked cell's value flipped (0↔1).  
- Neighbor values updated according to the glyph's rules.
