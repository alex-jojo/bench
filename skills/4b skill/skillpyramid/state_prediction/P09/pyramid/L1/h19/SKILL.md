---
name: state-prediction-p09-h19
description: |
  Applies glyph-specific rules to flip the clicked cell's value while preserving neighbor states.
---

# State Prediction for P09 H19

## Purpose  
Applies glyph-specific rules to flip the clicked cell's value while preserving neighbor states.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- As a specialized implementation of the base cell-flip operation.  

## Inputs / Expected Context  
- A cell with glyph g1, g2, or g3.  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: clicking a cell with glyph g1, g2, or g3 | provides: flipping the clicked cell and leaving neighbors unchanged]  
3. Verify the clicked cell's value has toggled (0→1 or 1→0).  

## Verification  
- Confirm the clicked cell's value has toggled.  
- Ensure no neighboring cells have been modified.  

## Constraints / Guardrails  
- Relies on cell-flip-base for core flipping logic.  
- Applies to all glyphs (g1, g2, g3) regardless of specific neighbor rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
