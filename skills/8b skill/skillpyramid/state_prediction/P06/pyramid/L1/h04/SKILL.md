---
name: state-prediction-p06-h04
description: |
  Skill for P06: Transition Rules for Glyphs g1, g2, g3 using reusable cell flipping logic
---

# Skill for P06: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific cell flipping and neighbor interaction rules for P06 using a reusable core operation.

## When to Use
- When handling transition rules for P06's 3x3 grid with glyphs g1, g2, g3.
- When the clicked cell's glyph and value are known.
- When neighbor interactions depend on glyph type and cell value.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Delegate to Reusable Logic**: Use [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: value-dependent neighbor interactions] to handle flipping and neighbor interactions.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate that neighbors are flipped according to glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by glyph-specific rules.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
