---
name: cell-flip-base
description: |
  Flips the clicked cell's value (0→1 or 1→0) with no neighbor modifications
---

# Basic Cell Toggle  

## Purpose  
Toggles the value of a clicked cell between 0 and 1 without affecting neighboring cells.  

## When to Use  
- When a cell is clicked and the goal is to flip its state independently of neighbors.  
- As a foundational operation for higher-level skills that require cell toggling.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. Flip the cell's value: 0 → 1 or 1 → 0.  
3. Leave all neighboring cells unchanged.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells have been modified.  

## Constraints / Guardrails  
- No neighbor modifications are applied.  
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
