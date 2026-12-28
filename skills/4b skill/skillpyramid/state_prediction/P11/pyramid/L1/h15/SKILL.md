---
name: state-prediction-p11-h15
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply universal cell-flip rules for glyphs g1, g2, g3, delegating to a base atomic skill for value toggling.

## When to Use
When a cell is clicked and no neighbor-based rules are applicable.

## Inputs / Expected Context
- A cell with any glyph (g1, g2, g3).
- The cell's current value (0 or 1).

## Workflow
[reuse skill: base-cell-flip | when: clicking a cell with glyph g1, g2, or g3 | provides: flipping the clicked cell's value without affecting neighbors]

## Verification
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.

## Constraints / Guardrails
- No neighbor cells are affected by the flip.
- Applies to all glyphs (g1, g2, g3) uniformly.
- Boundary cells (edges of the board) are treated as having no neighbors.

## Output
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
