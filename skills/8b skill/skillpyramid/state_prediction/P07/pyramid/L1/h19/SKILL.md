---
name: state-prediction-p07-h19
description: |
  Skill for P07: Transition Rules for g1, g2, g3 with basic flip reuse
---

# Skill for P07: Transition Rules for g1, g2, g3

## Purpose
Apply transition rules for g1, g2, and g3 glyphs using a reusable basic flip operation for g1/g2 cells.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires glyph-specific neighbor interaction rules
- May need boundary clipping and non-chained updates

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- Clicked cell position (row/column)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Check Value**: Read the original value (0 or 1) of the clicked cell
3. **[reuse skill: state-prediction-p07-basic-flip | when: g1/g2 click | provides: cell flip without neighbors]**
4. **Handle Glyph-Specific Rules**:
   - For **g2**: If clicked cell is 1, flip diagonally down-left neighbor
   - For **g3**: If clicked cell is 0, flip cell to the left
5. **Simultaneous Updates**: Execute all changes using the original board state
6. **Boundary Clipping**: Ensure edge cells only affect valid neighbors

## Verification
- Confirm clicked cell value is flipped for g1/g2
- Validate neighbor flips for g2/g3 based on original values
- Ensure no unintended neighbor modifications
- Confirm operation uses pre-click board state

## Constraints / Guardrails
- Only applies to g1, g2, g3 glyphs
- g2 rules require clicked cell to be 1
- g3 rules require clicked cell to be 0
- No chained clicks or delayed effects
- Must verify glyph before applying rules

## Output
- Updated board state with:
  - Flipped g1/g2 cell (via basic-flip)
  - Optional neighbor flips for g2/g3 based on original values
  - All other cells unchanged
