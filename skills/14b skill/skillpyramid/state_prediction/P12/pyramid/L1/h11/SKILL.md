---
name: state-prediction-p12-h11
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 in Instance P12
---

# Transition Rules for Glyphs g1, g2, g3 in Instance P12

## Purpose
Define glyph-specific state transition rules for Instance P12 based on observed click behaviors

## When to Use
When predicting board state changes after clicking cells with glyphs g1, g2, or g3 in Instance P12

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type

## Workflow
1. Identify the clicked cell's glyph type (g1, g2, or g3) and current value (0 or 1)
2. Apply the corresponding glyph-specific rule:
   - **g1**: [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle clicked cell] and flip the cell below (row+1, same column) if value is 1; [reuse skill: cell-toggle | when: clicked cell is 0 | provides: toggle clicked cell] if value is 0
   - **g2**: [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle clicked cell] and flip the cell above (row-1, same column) if value is 1 AND in column 1; [reuse skill: cell-toggle | when: clicked cell is 0 or 1 | provides: toggle clicked cell] otherwise
   - **g3**: [reuse skill: cell-toggle | when: clicked cell is 0 or 1 | provides: toggle clicked cell] regardless of value
3. Clip changes at board boundaries
4. Apply all changes simultaneously using original board state

## Verification
Confirm that:
- The clicked cell's value is toggled via [reuse skill: cell-toggle]
- Additional neighbor modifications follow glyph-specific rules
- No unintended cell modifications occur

## Constraints / Guardrails
- Only the clicked cell and its specified neighbors are modified
- Boundary conditions are respected (no wrap-around)
- Changes are applied simultaneously using original state
- Glyph-specific rules take precedence over general patterns

## Output
Board state with updated cell values based on glyph-specific transition rules
