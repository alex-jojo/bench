---
name: state-prediction-p01-h11
description: |
  Skill Output
---

### Skill Output

[reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor updates]

## Purpose
Applies glyph-specific cell flip and neighbor modification rules through the core "flip-cell" skill.

## When to Use
- When a cell is clicked and needs to be toggled.
- When the glyph and cell state determine neighbor interactions.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
1. Identify the glyph of the clicked cell.
2. Check the clicked cell's original value (0 or 1).
3. [reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor updates]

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
