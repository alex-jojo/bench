---
name: state-prediction-p06-h05
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 using reusable cell-flipping logic
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific cell flipping and neighbor interaction rules based on the clicked cell's value and glyph type by reusing a shared atomic operation.

## When to Use
- When determining the effect of clicking a cell with glyph g1, g2, or g3.
- When the cell's value (0 or 1) before the click is known.
- When neighbor interactions depend on both glyph type and cell value.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Trigger Reuse**: Execute the [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value | provides: flip cell and value-dependent neighbors]

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).  
- Validate that neighbors are flipped according to the glyph and value rules.  
- Ensure boundary conditions (e.g., edge cells) are handled correctly.  

## Constraints / Guardrails
- Assumes neighbor interactions are defined by glyph-specific rules.  
- Requires the original board state for simultaneous updates.  
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
