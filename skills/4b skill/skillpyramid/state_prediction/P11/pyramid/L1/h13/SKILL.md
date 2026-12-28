---
name: state-prediction-p11-h13
description: |
  State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply state transitions for glyphs g1, g2, and g3, delegating base cell flipping to a reusable skill.

## When to Use  
When a cell is clicked with glyph g1, g2, or g3, and the board state needs to be updated according to specific rules.

## Inputs / Expected Context  
- A cell with glyph g1, g2, or g3.  
- The cell's current value (0 or 1).  
- The board state for neighbor checks.

## Workflow  
1. Identify the glyph of the clicked cell.  
2. For g1 or g2:  
   [reuse skill: base-cell-flip | when: clicking g1 or g2 | provides: flip clicked cell]  
3. For g3:  
   [reuse skill: base-cell-flip | when: clicking g3 | provides: flip clicked cell]  
   - If the **right neighbor** exists and is 0, flip it to 1.  
4. Apply changes simultaneously using the original board state.

## Verification  
Confirm the clicked cell's value is flipped (0 ↔ 1) for g1/g2/g3, and the right neighbor is flipped if applicable. No other neighbors are modified.

## Constraints / Guardrails  
- No neighbor cells are affected by the base flip (g1/g2/g3).  
- For g3, only the right neighbor is modified.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1) for g1/g2/g3, with the right neighbor flipped if applicable.
