---
name: state-prediction-p06-h20
description: |
  Skill for P06: Transition Rules for Glyphs g1, g2, g3 with Reused Flipping Logic
---

# Skill for P06: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific flipping rules to cells and their neighbors based on their value, using a reusable core operation.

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
[reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: cell with known glyph and value is clicked | provides: flipping with value-dependent neighbor interaction]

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
