---
name: state-prediction-p01-h16
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State Transition Rules for Glyphs g1, g2, and g3

## Purpose
Delegates cell flipping and neighbor modifications to a reusable atomic skill for glyphs g1, g2, and g3.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- When the board requires toggling a cell's value and applying glyph-specific neighbor rules.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
[reuse skill: flip-cell | when: glyph is g1, g2, or g3 | provides: cell flip and neighbor updates]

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
