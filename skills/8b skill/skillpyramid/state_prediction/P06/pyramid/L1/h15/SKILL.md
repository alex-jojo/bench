---
name: state-prediction-p06-h15
description: |
  Skill: Delegate cell flipping and neighbor interaction to reusable glyph-based operation
---

# Skill: Cell Flipping Rule for Glyphs g1, g2, g3

## Purpose
Delegate cell flipping and value-dependent neighbor interactions to a reusable skill based on glyph type (g1, g2, g3) and cell value (0/1).

## When to Use
- When a cell with a known glyph (g1, g2, g3) is clicked.
- When the cell's value (0 or 1) before the click is known.
- When neighbor interactions depend on both glyph type and cell value.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell (right, left, up, down, etc.).

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Invoke Shared Operation**:
   ```text
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: glyph-based flipping with neighbor interaction]
   ```

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate that neighbors are flipped according to the glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Relies on the shared skill's defined glyph-value rules for neighbor interactions.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
