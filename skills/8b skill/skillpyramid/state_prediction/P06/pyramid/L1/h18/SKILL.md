---
name: state-prediction-p06-h18
description: |
  Skill: Apply glyph-specific cell flipping with reusable neighbor interaction logic
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Delegate glyph-specific cell flipping and neighbor interactions to a reusable core operation.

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
3. **Apply Core Operation**:
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph is known | provides: flip cell and neighbors based on glyph and value]
4. **Boundary Handling**: Ignore out-of-bounds neighbors (e.g., no left neighbor for leftmost cells).
5. **Simultaneous Updates**: Apply all changes based on the original board state before the click.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate that neighbors are flipped according to glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by the core skill's rules.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
