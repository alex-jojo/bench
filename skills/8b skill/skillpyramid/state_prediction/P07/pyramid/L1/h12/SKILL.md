---
name: state-prediction-p07-h12
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with basic-flip reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules for g1, g2, and g3 cells, using a reusable basic-flip operation for g1/g2.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires glyph-specific neighbor interaction rules
- Needs to preserve boundary handling logic

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Check Value**: Read the original value (0 or 1) of the clicked cell
3. **Apply Rule**:  
   - For **g1**: Flip the cell and its diagonally up-right neighbor (if within bounds)  
   - For **g2**: [reuse skill: state-prediction-p07-basic-flip | when: g2 click | provides: cell flip]  
   - For **g3**: Flip the cell itself  
4. **Simultaneous Updates**: Apply all changes based on the original board state, ignoring chained effects.  

## Verification
- Confirm g1 cells flip themselves and diagonally up-right neighbors  
- Ensure g2 cells use basic-flip for value toggling  
- Validate g3 cells flip themselves  
- All changes applied using pre-click board state  

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs  
- g1 has specific neighbor interaction rules  
- g2 uses basic-flip for universal cell flipping  
- g3 follows simple value inversion  
- No boundary effects for g1/g2 (handled in basic-flip)  

## Output
- Updated board state with glyph-specific changes  
- All operations based on original board state
