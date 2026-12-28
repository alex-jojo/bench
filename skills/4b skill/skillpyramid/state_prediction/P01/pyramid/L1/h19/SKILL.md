---
name: state-prediction-p01-h19
description: |
  Applies state transitions for glyphs g1, g2, and g3 by delegating to the flip-cell operation for cell toggling and neighbor modifications.
---

# State-Transition Rules for Glyphs g1, g2, and g3  

## Purpose  
Applies state transitions for glyphs g1, g2, and g3 by delegating to the flip-cell operation for cell toggling and neighbor modifications.  

## When to Use  
- When a cell is clicked and needs to be toggled based on its glyph and original state.  
- When neighbor modifications are required according to the glyph-specific rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The clicked cell's original value (0 or 1).  
- The original values of neighboring cells.  

## Workflow  
[reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor modifications]  
1. Identify the glyph of the clicked cell.  
2. Apply the flip-cell operation to toggle the clicked cell and modify neighbors according to the glyph's rules.  
3. Update the board simultaneously using the original state before the click.  

## Verification  
- Confirm the clicked cell's value has flipped.  
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.  

## Constraints / Guardrails  
- Only apply neighbor modifications as defined by the glyph and cell state.  
- Clip at board boundaries; ignore cells outside the board.  
- Do not chain clicks; apply all changes simultaneously.  

## Output  
- The clicked cell's value flipped (0↔1).  
- Neighboring cells updated according to the glyph-specific rules.
