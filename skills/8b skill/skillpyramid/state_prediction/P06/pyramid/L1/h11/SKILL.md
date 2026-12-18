---
name: state-prediction-p06-h11
description: |
  Skill for P06: Transition Rules for Glyphs g1, g2, g3 using reusable cell flipping logic
---

# Cell Flipping with Glyph and Value-Based Neighbor Interaction for P06

## Purpose
Apply transition rules for glyphs g1, g2, and g3 by reusing the `cell-flipping-with-glyph-value-neighbor-interaction` skill for cell and neighbor updates.

## When to Use
- When handling P06 tasks with glyphs g1, g2, or g3.
- When the clicked cell's value (0 or 1) and glyph type are known.
- When neighbor interactions depend on glyph-specific rules.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell (right, left, up, down, etc.).

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Delegate to Shared Skill**: Use the `cell-flipping-with-glyph-value-neighbor-interaction` skill to apply glyph-specific rules based on the cell's value and neighbors.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1) according to glyph rules.
- Validate neighbor interactions match the glyph's defined behavior.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by the shared skill's rules.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.

[reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph is g1, g2, or g3 | provides: flip cell and apply glyph-specific neighbor interactions]
