---
name: state-prediction-p10-h03
description: |
  When to use state-prediction-p10-h03.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3 using a reusable cell-flip operation.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- When neighbor effects are defined by the glyph's rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Trigger the cell-flip-operation** for the clicked cell and its neighbors.  
4. **Apply neighbor effects** using the cell-flip-operation's rules:  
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

[reuse skill: cell-flip-operation | when: glyph is clicked | provides: cell flip and neighbor effects]
