---
name: state-prediction-p05-h17
description: |
  Skill Output
---

# State-Prediction for P05 H17

## Purpose
Applies state-transition rules for glyphs g1, g2, and g3, ensuring consistent cell flips and neighbor updates based on the clicked cell's value and glyph type.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To apply standardized state transitions for all three glyphs.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. Identify the glyph of the clicked button.  
2. Check the original value of the clicked cell (before the click).  
3. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state transition rules]  
4. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.  
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).  
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.  
- Only apply neighbor changes if the neighbor exists.  
- Rules based on observed patterns; untested cases require refinement.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
