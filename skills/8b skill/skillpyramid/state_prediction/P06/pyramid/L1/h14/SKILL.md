---
name: state-prediction-p06-h14
description: |
  Skill for P06: Button Transition Rules with Reused Flipping Logic
---

# Skill for P06: Button Transition Rules

## Purpose
Apply cell flipping and neighbor interactions based on glyph type and value using a shared atomic operation.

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
1. [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph is g1, g2, or g3 | provides: flip cell and apply neighbor interactions based on glyph and value]

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1) as per the shared skill's rules.
- Validate that neighbors are flipped according to the glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by glyph-specific rules in the shared skill.
- Requires the original board state for simultaneous updates.

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
