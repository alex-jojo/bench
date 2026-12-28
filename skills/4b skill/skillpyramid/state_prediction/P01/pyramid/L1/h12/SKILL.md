---
name: state-prediction-p01-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (reuses flip-cell for core flipping logic)
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies state transitions for glyphs g1, g2, and g3 by delegating core flipping logic to a reusable skill.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- When the skill needs to handle cell flipping and neighbor modifications based on glyph rules.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
1. **Identify the glyph** of the clicked cell.
2. [reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor modifications]
3. Apply the results of the flip-cell operation to the board state.

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1).
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.

## Constraints / Guardrails
- Only apply neighbor modifications as defined by the glyph and cell state.
- Clip at board boundaries; ignore cells outside the board.
- Do not chain clicks; apply all changes simultaneously.

## Output
- The clicked cell's value flipped (0↔1).
- Neighboring cells updated according to the glyph-specific rules.
