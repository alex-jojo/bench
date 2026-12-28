---
name: state-prediction-p09-h07
description: |
  Handles glyph g1 and g2 cell clicks by delegating to a base cell-flip skill
---

# Glyph g1/g2 State Prediction

## Purpose  
Delegates cell state toggling for g1 and g2 glyphs using a reusable base skill.

## When to Use  
- When processing clicks on cells with glyph g1 or g2  
- As a specialized implementation of the base cell-flip capability  

## Inputs / Expected Context  
- A cell with glyph g1 or g2  
- The cell's current value (0 or 1)  
- The original board state before the click  

## Workflow  
1. [reuse skill: cell-flip-base | when: clicking a cell with glyph g1 or g2 | provides: flips the clicked cell's value with no neighbor modifications]  
2. Verify the cell's value has been flipped (0→1 or 1→0)  
3. Confirm no neighboring cells have been modified  

## Verification  
- The clicked cell's value has been flipped (0→1 or 1→0)  
- All neighboring cells remain unchanged from their original state  

## Constraints / Guardrails  
- Only applies to cells with glyph g1 or g2  
- Assumes the clicked cell is within board boundaries  
- Does not handle g3 glyph interactions (requires separate implementation)  

## Output  
The clicked g1/g2 cell's value is flipped (0→1 or 1→0) with no changes to neighboring cells
