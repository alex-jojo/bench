---
name: state-prediction-p09-h02
description: |
  Flips the clicked cell's value with specialized neighbor modifications based on glyph and value
---

# State Prediction for Glyph g1 Rules

## Purpose  
Applies specific neighbor modifications to cell flips based on glyph and value, using a base flip operation.

## When to Use  
- When a cell with glyph g1 is clicked, and the goal is to apply value-dependent neighbor flips.  
- As a specialized implementation of cell-flip-base with additional neighbor rules.  

## Inputs / Expected Context  
- A cell with glyph g1 (value 0 or 1).  
- The cell's position (row/col) for boundary checks.  

## Workflow  
1. Identify the glyph (g1) and the original value (0 or 1) of the clicked cell.  
2. [reuse skill: cell-flip-base | when: clicked cell | provides: flipped value]  
3. Apply value-dependent neighbor modifications:  
   - **When clicked (value 1):** Flip the clicked cell and its right/down neighbors.  
   - **When clicked (value 0):** Flip the clicked cell and its right neighbor. Down neighbor remains unchanged.  
4. Apply boundary checks:  
   - If on edge, adjust neighbor references (e.g., down neighbor of D is G).  
   - If in corner, ignore out-of-bounds neighbors (e.g., I has no right/down neighbors).  

## Verification  
- Confirm the clicked cell's value has been flipped (0→1 or 1→0).  
- Verify neighbor modifications match the glyph's rule and boundary conditions.  

## Constraints / Guardrails  
- Only applies to glyph g1.  
- Boundary conditions must be explicitly checked before neighbor modifications.  
- Does not interfere with other glyph rules (g2/g3).  

## Output  
The clicked cell's value is flipped with value-dependent neighbor modifications, respecting boundary rules.
