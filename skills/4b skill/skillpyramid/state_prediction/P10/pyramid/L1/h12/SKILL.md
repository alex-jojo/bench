---
name: state-prediction-p10-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies state transitions for glyphs g1, g2, and g3, delegating core operations to a reusable cell flip mechanism.

## When to Use  
- When processing clicks on cells with glyphs g1, g2, or g3.  
- When applying flip rules and neighbor effects as defined by the glyph.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
[reuse skill: cell-flip-operation | when: glyph is g1, g2, or g3 | provides: flip and neighbor effects]  
1. Identify the glyph of the clicked cell.  
2. Check the cell's original value (0 or 1).  
3. Apply the flip operation (0↔1) for the clicked cell.  
4. Apply neighbor effects based on the glyph's rules.  
5. Repeat for subsequent clicks, using the original board state for all calculations.  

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
