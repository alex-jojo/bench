---
name: state-prediction-p01-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies state transitions for glyphs g1, g2, and g3 by delegating to a reusable flip mechanism.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- When the board state needs to be updated based on the clicked cell's glyph and value.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's original value** (0 or 1).
3. [reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor updates]
4. Apply the same rule to all subsequent clicks, regardless of the board state.

## Verification
- Confirm the clicked cell's value has flipped.
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.

## Constraints / Guardrails
- Only apply neighbor modifications as defined by the glyph and cell state.
- Clip at board boundaries; ignore cells outside the board.
- Do not chain clicks; apply all changes simultaneously.

## Output
- The clicked cell's value flipped (0↔1).
- Neighboring cells updated according to the glyph-specific rules.
