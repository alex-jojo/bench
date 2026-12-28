---
name: state-prediction-p01-h10
description: |
  Predicts cell states after clicks using glyph-specific rules and neighbor modifications.
---

# State Prediction - P01-H10

## Purpose
Predicts the outcome of cell clicks based on glyph-specific flipping and neighbor modifications.

## When to Use
- When analyzing cell click effects for a 3x3 board with glyphs g1, g2, and g3.
- When verifying that glyph-specific rules apply consistently to all cell states.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. [reuse skill: flip-cell | when: glyph is identified | provides: cell flip and neighbor updates].  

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
