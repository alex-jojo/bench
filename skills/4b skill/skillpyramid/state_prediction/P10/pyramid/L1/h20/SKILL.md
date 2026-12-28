---
name: state-prediction-p10-h20
description: |
  Delegates state transitions for glyphs g1, g2, and g3 to the cell-flip-operation skill
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Delegates state transitions for glyphs g1, g2, and g3 to the cell-flip-operation skill, ensuring consistent application of flip rules and neighbor effects.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- When neighbor effects need to be applied based on the glyph's rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
1. [reuse skill: cell-flip-operation | when: cell clicked | provides: flip and neighbor effects]  
   - The cell-flip-operation handles the core atomic operation of flipping the clicked cell's value and applying neighbor effects based on the glyph.  
2. Use the original board state for all calculations.  
3. Clip at board boundaries; ignore out-of-bounds neighbors.  

## Verification  
- Confirm the cell's value has flipped (0↔1) via the delegated operation.  
- Verify neighbor changes match the glyph's defined rules through the delegated process.  

## Constraints / Guardrails  
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Ensure the cell-flip-operation is properly referenced for all glyph types.  
- Preserve original board state for simultaneous updates.  

## Output  
- The clicked cell's value flipped (0↔1) via the cell-flip-operation.  
- Neighbor values updated according to the glyph's rules through the delegated operation.
