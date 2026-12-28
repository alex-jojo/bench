---
name: state-prediction-p01-h02
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define state-transition rules for glyphs g1, g2, and g3, delegating core flipping and neighbor modification logic to a reusable skill.

## When to Use
- When applying state transitions for cells with glyphs g1, g2, or g3.
- When a cell is clicked and needs to be toggled with neighbor modifications.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
[reuse skill: flip-cell | when: glyph is determined | provides: flipping and neighbor modifications]
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's original value** (0 or 1).
3. **Apply the flip-cell skill** to handle the clicked cell's flip and neighbor modifications.
4. **Update the board** simultaneously using the original state before the click.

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
