---
name: state-prediction-p10-h11
description: |
  Skill: Button Click Transition Rules
---

# Button Click Transition Rules

## Purpose  
Predicts the board state after a click by delegating to the cell-flip-operation skill.

## When to Use  
- When a button is clicked and its glyph determines the flip behavior.  
- When neighbor effects are defined by the glyph's rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
[reuse skill: cell-flip-operation | when: glyph identified | provides: cell flip and neighbor effects]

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
