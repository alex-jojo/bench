---
name: state-prediction-p07-h08
description: |
  Skill Output with base-cell-flip reuse reference
---

# State Prediction - P07 H08

## Purpose  
Applies base-cell-flip for cell toggling and handles glyph-specific neighbor effects.

## When to Use  
When a cell is clicked, and the action depends on its glyph (g1/g2/g3).

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Neighbor cells' original values (for g2/g3).

## Workflow  
1. [reuse skill: base-cell-flip | when: clicking any glyph | provides: flip clicked cell (0↔1)]  
2. For g2/g3:  
   - If neighbor is 0, flip it to 1.  
   - If neighbor is 1, leave it unchanged.  

## Verification  
Confirm clicked cell flips (0↔1) and neighbors follow g2/g3 rules.

## Constraints / Guardrails  
- Base-cell-flip applies to all glyphs (g1/g2/g3).  
- Neighbor effects only for g2/g3.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with g2/g3 neighbors flipped if original value is 0.
